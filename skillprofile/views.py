from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from accounts.models import Profile
from roadmaps.services import activity_summary
from roadmaps.models import RoadmapProjectProgress, RoadmapProgress, SkillCertificationAttempt

from .forms import CertificationForm, EducationForm, ProfileForm, ProjectForm, SkillForm, WorkExperienceForm
from .models import Education, WorkExperience

# kind -> (form class, related name on the user, max items, label)
KINDS = {
    "skill": (SkillForm, "skills", 30, "skill"),
    "project": (ProjectForm, "projects", 10, "project"),
    "certification": (CertificationForm, "certifications", 10, "certification"),
}


def student_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        profile = Profile.objects.filter(user=request.user).first()
        if not profile or str(profile.role).lower() != "student":
            messages.error(request, "The skill profile is only available to student accounts.")
            return redirect("accounts:dashboard")
        return view(request, *args, **kwargs)

    return login_required(wrapper)


def _render(request, **forms):
    user = request.user
    student_profile = Profile.objects.get(user=user)
    skills = sorted(
        user.skills.all(),
        key=lambda s: (not s.is_verified, -(s.verified_score or 0), -s.level, s.name.lower()),
    )
    projects = list(user.projects.all())
    certifications = list(user.certifications.all())
    experiences = list(user.work_experiences.all())
    educations = list(user.education_entries.all())
    earned_certifications = list(SkillCertificationAttempt.objects.filter(student=user, passed=True))
    education_form = forms.get("education_form") or EducationForm()
    editing_education = forms.get("editing_education")
    for education in educations:
        education.edit_form = education_form if editing_education == education.pk else EducationForm(instance=education, prefix=f"education-{education.pk}")
    streak = activity_summary(user)
    completed_topics = sum(len(item.completed_stages) for item in RoadmapProgress.objects.filter(student=user))
    completed_projects = RoadmapProjectProgress.objects.filter(student=user, status=RoadmapProjectProgress.Status.COMPLETED).count()
    badges = [
        {"name": "First steps", "description": "Completed your first roadmap topic", "earned": completed_topics > 0, "icon": "↗"},
        {"name": "Week of learning", "description": "Built a seven-day learning streak", "earned": streak["longest"] >= 7, "icon": "🔥"},
        {"name": "Project finisher", "description": "Completed a roadmap project", "earned": completed_projects > 0, "icon": "✦"},
        {"name": "Certified", "description": "Passed a Growly skills certification", "earned": bool(earned_certifications), "icon": "✓"},
    ]
    verified = [s for s in skills if s.is_verified]

    checklist = [
        {"label": "Add at least 3 skills", "done": len(skills) >= 3},
        {"label": "Add a project", "done": bool(projects)},
        {"label": "Add a certification", "done": bool(certifications)},
        {"label": "Get a skill verified by an assessment", "done": bool(verified)},
        {"label": "Write a short introduction", "done": bool(student_profile.bio)},
    ]
    done = sum(item["done"] for item in checklist)

    return render(
        request,
        "skillprofile/profile.html",
        {
            "role": "student",
            "profile": student_profile,
            "nav_active": "skills",
            "skills": skills,
            "projects": projects,
            "experiences": experiences,
            "educations": educations,
            "certifications": certifications,
            "earned_certifications": earned_certifications,
            "badges": badges,
            "verified_count": len(verified),
            "streak": streak,
            "experience_form": forms.get("experience_form") or WorkExperienceForm(),
            "education_form": education_form,
            "editing_education": editing_education,
            "checklist": checklist,
            "strength": round(100 * done / len(checklist)),
            "skill_form": forms.get("skill_form") or SkillForm(student=user),
            "project_form": forms.get("project_form") or ProjectForm(),
            "certification_form": forms.get("certification_form") or CertificationForm(),
            "profile_form": forms.get("profile_form") or ProfileForm(user=user, instance=student_profile),
        },
    )


@student_required
def skill_profile(request):
    return _render(request)


@student_required
@require_POST
def edit_profile(request):
    profile = Profile.objects.get(user=request.user)
    form = ProfileForm(request.POST, user=request.user, instance=profile)
    if form.is_valid():
        form.save()
        messages.success(request, "Your profile details have been updated.")
        return redirect("skillprofile:profile")

    return _render(request, profile_form=form)


@student_required
@require_POST
def add_item(request, kind):
    if kind not in KINDS:
        raise Http404
    form_class, related, limit, label = KINDS[kind]

    if getattr(request.user, related).count() >= limit:
        messages.error(request, f"You can add up to {limit} {related}. Remove one first.")
        return redirect("skillprofile:profile")

    form_kwargs = {"student": request.user} if kind == "skill" else {}
    form = form_class(request.POST, request.FILES, **form_kwargs)
    if form.is_valid():
        obj = form.save(commit=False)
        obj.student = request.user
        obj.save()
        messages.success(request, f"Added {label}: {form.cleaned_data.get('name') or form.cleaned_data.get('title')}.")
        return redirect("skillprofile:profile")

    return _render(request, **{f"{kind}_form": form})


@student_required
@require_POST
def delete_item(request, kind, pk):
    if kind not in KINDS:
        raise Http404
    _, related, _, label = KINDS[kind]
    obj = get_object_or_404(getattr(request.user, related), pk=pk)
    obj.delete()
    messages.success(request, f"Removed {label}.")
    return redirect("skillprofile:profile")


@student_required
@require_POST
def add_experience(request):
    form = WorkExperienceForm(request.POST)
    if form.is_valid():
        experience = form.save(commit=False)
        experience.student = request.user
        experience.save()
        messages.success(request, "Work experience added to your profile.")
        return redirect("skillprofile:profile")
    return _render(request, experience_form=form)


@student_required
@require_POST
def delete_experience(request, pk):
    experience = get_object_or_404(WorkExperience, pk=pk, student=request.user)
    experience.delete()
    messages.success(request, "Work experience removed.")
    return redirect("skillprofile:profile")


@student_required
@require_POST
def add_education(request):
    form = EducationForm(request.POST)
    if form.is_valid():
        education = form.save(commit=False)
        education.student = request.user
        education.save()
        messages.success(request, "Education added to your profile.")
        return redirect("skillprofile:profile")
    return _render(request, education_form=form)


@student_required
@require_POST
def edit_education(request, pk):
    education = get_object_or_404(Education, pk=pk, student=request.user)
    form = EducationForm(request.POST, instance=education, prefix=f"education-{education.pk}")
    if form.is_valid():
        form.save()
        messages.success(request, "Education updated.")
        return redirect("skillprofile:profile")
    return _render(request, education_form=form, editing_education=pk)


@student_required
@require_POST
def delete_education(request, pk):
    education = get_object_or_404(Education, pk=pk, student=request.user)
    education.delete()
    messages.success(request, "Education removed.")
    return redirect("skillprofile:profile")


@student_required
def resume_builder(request):
    user = request.user
    profile = Profile.objects.get(user=user)
    return render(request, "skillprofile/resume_builder.html", {
        "role": "student", "nav_active": "resume", "profile": profile,
        "skills": user.skills.all(), "projects": user.projects.all(),
        "experiences": user.work_experiences.all(), "educations": user.education_entries.all(), "manual_certifications": user.certifications.all(),
        "earned_certifications": SkillCertificationAttempt.objects.filter(student=user, passed=True),
    })
