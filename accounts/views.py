import logging
from datetime import timedelta
from smtplib import SMTPException

from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.core.mail import send_mail
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.views.decorators.http import require_POST

from internships.models import Application, Company, Internship, Interview
from roadmaps.content import ROADMAPS, calculate_roadmap_progress
from roadmaps.certifications import CERTIFICATIONS
from roadmaps.models import RoadmapProgress, SkillCertificationAttempt
from skillprofile.models import Skill

from .forms import EmailAuthenticationForm, RegistrationForm
from .models import Profile

logger = logging.getLogger(__name__)

STUDENT_WELCOME_BODY = """Hi {name},

Welcome to Growly! 🌱 Your student account is ready.

Growly is built around one idea: your skills matter more than your resume. Here's what you can do here:

  1. Showcase your work: add your skills, projects and certificates. Companies can visit your profile and see what you can actually do.
  2. Follow a roadmap: pick any programming language and get a clear path from beginner to job-ready.
  3. Solve problems: practice with coding challenges and build real confidence.
  4. Find internships: browse openings and apply with a short cover note.
  5. Track your progress: companies may assign you a test, so you can show your skills in action. Follow every application on your dashboard:

     Applied → Test Assigned → Test Completed → Shortlisted → Interview → Selected / Rejected

A complete profile gets noticed first. Not sure where to begin? Pick a language roadmap and solve your first problem:
{url}

Questions or need help? Just reply to this email and we'll get back to you.

Make your skills go places.
The Growly team
"""

COMPANY_WELCOME_BODY = """Hi {name},

Welcome to Growly! 🌱 Your company account is ready.

Growly helps you hire interns based on what they can actually do, not just what's on their resume. Here's how to get started:

  1. Set up your company profile: tell students who you are and what you do. Our team will review and approve it.
  2. Post your internships: list the roles and the skills you're looking for.
  3. Set your own questions: add custom questions and tests to see how candidates think and solve problems.
  4. Explore talent: visit student profiles to see their skills, projects and certificates.
  5. Manage your hiring pipeline: move every candidate through each stage from one dashboard:

     Applied → Test Assigned → Test Completed → Shortlisted → Interview → Selected / Rejected

Please note: until your company is approved, your internships stay hidden from students. Completing your profile is the fastest way to get approved.

Start by completing your company profile:
{url}

Questions or need help? Just reply to this email and we'll get back to you.

We're glad to have you on board.
The Growly team
"""


class EmailLoginView(LoginView):
    template_name = "accounts/login.html"
    authentication_form = EmailAuthenticationForm
    redirect_authenticated_user = True


class AccountLogoutView(LogoutView):
    http_method_names = ["post"]
    next_page = reverse_lazy("accounts:login")


def register(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    form = RegistrationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        try:
            dashboard_url = request.build_absolute_uri(reverse("accounts:dashboard"))
            welcome_body = {
                Profile.Role.STUDENT: STUDENT_WELCOME_BODY,
                Profile.Role.COMPANY: COMPANY_WELCOME_BODY,
            }[user.profile.role].format(name=user.first_name, url=dashboard_url)
            send_mail(
                "Welcome to Growly",
                welcome_body,
                None,
                [user.email],
                fail_silently=False,
            )
        except (OSError, SMTPException):
            logger.exception("Could not send welcome email to user %s", user.pk)
            messages.warning(
                request,
                "Your account was created, but we couldn't send the welcome email.",
            )
        else:
            messages.success(request, "Your account was created. Welcome to Growly!")
        return redirect("accounts:dashboard")

    return render(request, "accounts/register.html", {"form": form})


# ---------------------------------------------------------------------------
# Dashboard
# ---------------------------------------------------------------------------

# Pipeline labels come from the model so the two can never drift apart.
STAGES = [label for value, label in Application.Stage.choices if value != Application.Stage.REJECTED]


def build_journey(current_stage):
    """Turn a stage label into [{label, state}] where state is done / current / todo."""
    if current_stage not in STAGES:
        return None
    idx = STAGES.index(current_stage)
    return [
        {"label": label, "state": "done" if i < idx else "current" if i == idx else "todo"}
        for i, label in enumerate(STAGES)
    ]


_SKILL_ALIASES = {
    "html5": "html",
    "css3": "css",
    "js": "javascript",
    "ts": "typescript",
    "react.js": "react",
    "reactjs": "react",
    "vue.js": "vue",
    "vuejs": "vue",
    "node": "node.js",
    "nodejs": "node.js",
    "expressjs": "express",
    "drf": "django rest framework",
    "postgres": "postgresql",
    "tailwind": "tailwind css",
    "tailwindcss": "tailwind css",
}


def _normalize_skill(name):
    cleaned = str(name or "").strip().lower()
    return _SKILL_ALIASES.get(cleaned, cleaned)


def _skill_set(values):
    if isinstance(values, str):
        values = values.split(",")
    return {_normalize_skill(s) for s in values if str(s or "").strip()}


def _match_percent(student_skills, internship_skills):
    """Share of the internship's required skills the student has. None if unknown."""
    if not student_skills or not internship_skills:
        return None
    return round(100 * len(student_skills & internship_skills) / len(internship_skills))


def student_context(user, profile):
    applications = Application.objects.filter(student=user).select_related("internship__company")
    now = timezone.now()
    today = timezone.localdate()

    avg_score = applications.aggregate(avg=Avg("test_score"))["avg"]
    upcoming_qs = Interview.objects.filter(
        application__student=user, scheduled_at__gte=now
    ).select_related("application__internship__company")[:4]

    # Journey: the most recent application that is still alive.
    latest = applications.exclude(stage=Application.Stage.REJECTED).first()
    journey = None
    if latest:
        journey = {
            "title": latest.internship.title,
            "company": latest.internship.company.name,
            "steps": build_journey(latest.get_stage_display()),
        }

    # Recommendations: open internships the student hasn't applied to yet.
    # Matching uses the student's Skill profile (and Profile.skills if present).
    saved_skills = list(Skill.objects.filter(student=user).values_list("name", flat=True))
    student_skills = _skill_set(saved_skills) | _skill_set(getattr(profile, "skills", ""))
    applied_ids = applications.values_list("internship_id", flat=True)
    open_internships = (
        Internship.objects.filter(status=Internship.Status.OPEN, company__is_approved=True)
        .exclude(id__in=applied_ids)
        .exclude(deadline__lt=today)
        .select_related("company")[:100]
    )
    recommended = [
        {
            "id": i.id,
            "title": i.title,
            "company": i.company.name,
            "location": i.location or "—",
            "mode": i.get_mode_display(),
            "skills": i.skill_list,
            "match": _match_percent(student_skills, _skill_set(i.skills)),
        }
        for i in open_internships
    ]
    recommended.sort(key=lambda r: (r["match"] is None, -(r["match"] or 0)))

    selected_progress = RoadmapProgress.objects.filter(student=user, is_selected=True).first()
    selected_roadmap = None
    if selected_progress and selected_progress.roadmap_key in ROADMAPS:
        roadmap = ROADMAPS[selected_progress.roadmap_key]
        stats = calculate_roadmap_progress(roadmap, selected_progress.completed_stages)
        selected_roadmap = {
            "key": selected_progress.roadmap_key,
            "title": roadmap["title"],
            "completed_count": stats["core_done"],
            "stage_count": stats["core_total"],
            "percent": stats["percent"],
        }

    verified_skills = [
        {"name": skill.name, "score": skill.verified_score, "verified": True, "source": "Assessment"}
        for skill in Skill.objects.filter(student=user, verified_score__isnull=False).order_by("-verified_score")
    ]
    verified_names = {_normalize_skill(skill["name"]) for skill in verified_skills}
    seen_certifications = set()
    for attempt in SkillCertificationAttempt.objects.filter(student=user, passed=True).order_by("-completed_at", "-started_at"):
        if attempt.certification_key in seen_certifications:
            continue
        seen_certifications.add(attempt.certification_key)
        certification = CERTIFICATIONS.get(attempt.certification_key)
        skill_name = certification["skill"] if certification else attempt.certificate_name
        if _normalize_skill(skill_name) in verified_names:
            continue
        verified_names.add(_normalize_skill(skill_name))
        verified_skills.append({
            "name": skill_name,
            "score": attempt.score,
            "verified": True,
            "source": "Growly certification",
            "certificate_code": attempt.certificate_code,
        })

    return {
        "stats": [
            {"label": "Applications", "value": applications.count(), "hint": "Total submitted"},
            {"label": "Problems solved", "value": 0, "hint": "Coming with the coding module"},
            {"label": "Skill score", "value": round(avg_score) if avg_score is not None else 0, "hint": "Average test score"},
            {"label": "Interviews", "value": Interview.objects.filter(application__student=user, scheduled_at__gte=now).count(), "hint": "Upcoming"},
        ],
        "journey": journey,
        "selected_roadmap": selected_roadmap,
        "has_student_skills": bool(student_skills),
        "recommended": recommended[:5],
        "upcoming": [
            {
                "day": timezone.localtime(i.scheduled_at).strftime("%d"),
                "month": timezone.localtime(i.scheduled_at).strftime("%b"),
                "title": f"Interview: {i.application.internship.title}",
                "detail": f"{i.application.internship.company.name} · {timezone.localtime(i.scheduled_at).strftime('%I:%M %p')}",
            }
            for i in upcoming_qs
        ],
        "applications": [
            {
                "title": a.internship.title,
                "company": a.internship.company.name,
                "applied_on": a.applied_at,
                "status": a.get_stage_display(),
            }
            for a in applications[:10]
        ],
        "skills": verified_skills,
    }


def company_context(user, profile):
    company = Company.objects.filter(owner=user).first()
    funnel = [{"stage": s, "count": 0} for s in STAGES]
    empty = {
        "stats": [
            {"label": "Active internships", "value": 0, "hint": "Currently open"},
            {"label": "Applicants", "value": 0, "hint": "All listings"},
            {"label": "Tests pending", "value": 0, "hint": "Awaiting review"},
            {"label": "Shortlisted", "value": 0, "hint": "Ready for interview"},
        ],
        "funnel": funnel,
        "internships": [],
        "applicants": [],
    }
    if company is None:
        return empty

    apps = Application.objects.filter(internship__company=company)
    counts = {row["stage"]: row["n"] for row in apps.values("stage").annotate(n=Count("id"))}
    labels = dict(Application.Stage.choices)
    funnel = [
        {"stage": label, "count": counts.get(value, 0)}
        for value, label in Application.Stage.choices
        if value != Application.Stage.REJECTED
    ]

    internships = company.internships.annotate(applicants=Count("applications"))[:8]
    recent = apps.select_related("student", "internship")[:6]

    return {
        "stats": [
            {"label": "Active internships", "value": company.internships.filter(status=Internship.Status.OPEN).count(), "hint": "Currently open"},
            {"label": "Applicants", "value": apps.count(), "hint": "All listings"},
            {"label": "Tests pending", "value": counts.get(Application.Stage.TEST_COMPLETED, 0), "hint": "Awaiting review"},
            {"label": "Shortlisted", "value": counts.get(Application.Stage.SHORTLISTED, 0), "hint": "Ready for interview"},
        ],
        "funnel": funnel,
        "internships": [
            {"title": i.title, "applicants": i.applicants, "deadline": i.deadline, "status": i.get_status_display()}
            for i in internships
        ],
        "applicants": [
            {
                "id": a.id,
                "name": a.student.get_full_name() or a.student.email,
                "role": a.internship.title,
                "score": a.test_score if a.test_score is not None else "—",
                "stage": labels[a.stage],
            }
            for a in recent
        ],
    }


def admin_context(user, profile):
    User = get_user_model()
    week_ago = timezone.now() - timedelta(days=7)
    pending = Company.objects.filter(is_approved=False).select_related("owner")[:6]
    recent_apps = Application.objects.select_related("student", "internship__company")[:8]

    return {
        "stats": [
            {"label": "Users", "value": User.objects.filter(is_staff=False).count(), "hint": "Registered"},
            {"label": "Companies", "value": Company.objects.filter(is_approved=True).count(), "hint": "Approved"},
            {"label": "Internships", "value": Internship.objects.count(), "hint": "Listed"},
            {"label": "Applications", "value": Application.objects.filter(applied_at__gte=week_ago).count(), "hint": "This week"},
        ],
        "pending_companies": [
            {"id": c.id, "name": c.name, "email": c.owner.email, "registered_on": c.created_at}
            for c in pending
        ],
        "problems": [],  # filled in once the question bank exists
        "activity": [
            {
                "text": f"{a.student.get_full_name() or a.student.email} applied to {a.internship.title} at {a.internship.company.name}",
                "when": a.applied_at,
            }
            for a in recent_apps
        ],
    }


@login_required
def dashboard(request):
    profile = Profile.objects.filter(user=request.user).first()
    # Adjust the keys below if your Profile.role values are different.
    role = str(profile.role).lower() if profile else "admin"

    builders = {"student": student_context, "company": company_context, "admin": admin_context}
    ctx = builders.get(role, admin_context)(request.user, profile)
    ctx.update({"role": role, "profile": profile})
    return render(request, "accounts/dashboard.html", ctx)


def _staff_required(user):
    return user.is_active and (user.is_staff or user.is_superuser)


@login_required
@require_POST
def approve_company(request, pk):
    if not _staff_required(request.user):
        messages.error(request, "Administrator access is required.")
        return redirect("accounts:dashboard")

    company = get_object_or_404(Company, pk=pk)
    company.is_approved = True
    company.save(update_fields=["is_approved"])
    messages.success(request, f"{company.name} has been approved.")
    return redirect("accounts:dashboard")


@login_required
@require_POST
def reject_company(request, pk):
    if not _staff_required(request.user):
        messages.error(request, "Administrator access is required.")
        return redirect("accounts:dashboard")

    company = get_object_or_404(Company, pk=pk)
    name = company.name
    company.delete()
    messages.success(request, f"{name}'s company profile was rejected.")
    return redirect("accounts:dashboard")
