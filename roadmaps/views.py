from functools import wraps
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import Profile

from .content import (
    ROADMAP_ORDER,
    ROADMAPS,
    build_diagram_data,
    calculate_roadmap_progress,
)
from .forms import CertificationStartForm, RoadmapSelectionForm, StageCompletionForm
from .models import NewsletterSubscription, RoadmapProgress, RoadmapProjectProgress, SkillCertificationAttempt
from .resources import GUIDES, NEWSLETTERS
from .resources import CODING_PROBLEMS
from .certifications import CERTIFICATIONS
from .services import activity_summary, record_activity


def student_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        profile = Profile.objects.filter(user=request.user).first()
        if not profile or profile.role != Profile.Role.STUDENT:
            messages.error(request, "Roadmaps are only available to student accounts.")
            return redirect("accounts:dashboard")
        return view(request, *args, **kwargs)

    return login_required(wrapper)


def _roadmap_cards(user):
    progress_by_key = {
        item.roadmap_key: item
        for item in RoadmapProgress.objects.filter(student=user)
    }
    cards = []
    selected_key = None
    for key in ROADMAP_ORDER:
        roadmap = ROADMAPS[key]
        progress = progress_by_key.get(key)
        completed_keys = progress.completed_stages if progress else []
        stats = calculate_roadmap_progress(roadmap, completed_keys)
        is_selected = bool(progress and progress.is_selected)
        if is_selected:
            selected_key = key
        cards.append(
            {
                "key": key,
                "title": roadmap["title"],
                "summary": roadmap["summary"],
                "core_done": stats["core_done"],
                "core_total": stats["core_total"],
                "total_done": stats["total_done"],
                "total_topics": stats["total_topics"],
                "percent": stats["percent"],
                "is_selected": is_selected,
            }
        )
    return cards, selected_key, progress_by_key


def _detail_context(user, roadmap_key, cards=None):
    roadmap = ROADMAPS.get(roadmap_key)
    if roadmap is None:
        raise Http404

    progress, _ = RoadmapProgress.objects.get_or_create(
        student=user, roadmap_key=roadmap_key
    )
    diagram = build_diagram_data(roadmap, progress.completed_stages)
    if cards is None:
        cards, _, _ = _roadmap_cards(user)

    nodes_payload = {
        node["key"]: {
            "key": node["key"],
            "topic": node["topic"],
            "kind": node["kind"],
            "parallel": bool(node.get("parallel")),
            "parallel_note": node.get("parallel_note", ""),
            "choice_group": node.get("choice_group", ""),
            "choice_label": node.get("choice_label", ""),
            "explanation": node["explanation"],
            "prerequisites": node["prereq_items"],
            "resources": node["resources"],
            "project": node.get("project", ""),
            "project_url": reverse("roadmaps:project_detail", args=[roadmap_key, node["key"]]) if node.get("project") else "",
            "completed": node["completed"],
        }
        for node in diagram["nodes"]
    }

    return {
        "role": "student",
        "nav_active": "roadmaps",
        "roadmap_key": roadmap_key,
        "roadmap": roadmap,
        "diagram": diagram,
        "nodes_payload": nodes_payload,
        "progress": diagram["progress"],
        "is_selected": progress.is_selected,
        "roadmaps": cards,
        "update_stage_url": reverse("roadmaps:update_stage", args=[roadmap_key]),
        "projects_url": reverse("roadmaps:projects", args=[roadmap_key]),
        "streak": activity_summary(user),
    }


@student_required
def index(request):
    cards, selected_key, _ = _roadmap_cards(request.user)
    return render(
        request,
        "roadmaps/index.html",
        {
            "role": "student",
            "nav_active": "roadmaps",
            "roadmaps": cards,
            "selected_key": selected_key,
        },
    )


@student_required
def detail(request, roadmap_key):
    ctx = _detail_context(request.user, roadmap_key)
    ctx["is_index"] = False
    return render(request, "roadmaps/detail.html", ctx)


@student_required
@transaction.atomic
def select(request):
    if request.method != "POST":
        return redirect("roadmaps:index")
    form = RoadmapSelectionForm(request.POST)
    if not form.is_valid():
        messages.error(request, "Choose a valid roadmap.")
        return redirect("roadmaps:index")

    roadmap_key = form.cleaned_data["roadmap_key"]
    RoadmapProgress.objects.filter(student=request.user, is_selected=True).update(
        is_selected=False
    )
    RoadmapProgress.objects.update_or_create(
        student=request.user,
        roadmap_key=roadmap_key,
        defaults={"is_selected": True},
    )
    messages.success(
        request, f"{ROADMAPS[roadmap_key]['title']} is now your selected roadmap."
    )
    return redirect("roadmaps:detail", roadmap_key=roadmap_key)


@student_required
@transaction.atomic
def update_stage(request, roadmap_key):
    roadmap = ROADMAPS.get(roadmap_key)
    if roadmap is None:
        raise Http404
    if request.method != "POST":
        return redirect("roadmaps:detail", roadmap_key=roadmap_key)

    wants_json = (
        request.headers.get("X-Requested-With") == "XMLHttpRequest"
        or "application/json" in request.headers.get("Accept", "")
    )
    progress = get_object_or_404(
        RoadmapProgress, student=request.user, roadmap_key=roadmap_key
    )
    form = StageCompletionForm(request.POST, roadmap_key=roadmap_key)
    if not form.is_valid():
        if wants_json:
            return JsonResponse({"ok": False, "error": "Choose a valid topic."}, status=400)
        messages.error(request, "Choose a valid topic.")
        return redirect("roadmaps:detail", roadmap_key=roadmap_key)

    completed = set(progress.completed_stages)
    stage_key = form.cleaned_data["stage_key"]
    is_completed = bool(form.cleaned_data["completed"])
    was_completed = stage_key in completed
    if is_completed:
        completed.add(stage_key)
    else:
        completed.discard(stage_key)

    valid_keys = {node["key"] for node in roadmap["nodes"]}
    progress.completed_stages = sorted(completed & valid_keys)
    progress.save(update_fields=["completed_stages", "updated_at"])
    if is_completed and not was_completed:
        record_activity(request.user)

    if wants_json:
        stats = calculate_roadmap_progress(roadmap, progress.completed_stages)
        return JsonResponse(
            {
                "ok": True,
                "stage_key": stage_key,
                "completed": stage_key in stats["completed_keys"],
                "progress": {
                    "core_done": stats["core_done"],
                    "core_total": stats["core_total"],
                    "percent": stats["percent"],
                    "total_done": stats["total_done"],
                    "total_topics": stats["total_topics"],
                    "optional_done": stats["optional_done"],
                    "completed_keys": sorted(stats["completed_keys"]),
                },
            }
        )

    messages.success(request, "Roadmap progress saved.")
    return redirect("roadmaps:detail", roadmap_key=roadmap_key)


def _project_cards(user, roadmap_key):
    roadmap = ROADMAPS.get(roadmap_key)
    if roadmap is None:
        raise Http404
    progress_by_key = {
        item.project_key: item
        for item in RoadmapProjectProgress.objects.filter(student=user, roadmap_key=roadmap_key)
    }
    cards = []
    for node in roadmap["nodes"]:
        if not node.get("project"):
            continue
        progress = progress_by_key.get(node["key"])
        cards.append({
            "key": node["key"],
            "topic": node["topic"],
            "title": f"{node['topic']} project",
            "summary": node["project"],
            "kind": node.get("kind", "main"),
            "status": progress.status if progress else "not_started",
            "url": reverse("roadmaps:project_detail", args=[roadmap_key, node["key"]]),
        })
    return roadmap, cards


@student_required
def projects(request, roadmap_key):
    roadmap, cards = _project_cards(request.user, roadmap_key)
    return render(request, "roadmaps/projects.html", {
        "role": "student", "nav_active": "roadmaps", "roadmap": roadmap,
        "roadmap_key": roadmap_key, "project_cards": cards,
    })


@student_required
def project_detail(request, roadmap_key, project_key):
    roadmap = ROADMAPS.get(roadmap_key)
    if roadmap is None:
        raise Http404
    node = next((item for item in roadmap["nodes"] if item["key"] == project_key and item.get("project")), None)
    if node is None:
        raise Http404
    progress = RoadmapProjectProgress.objects.filter(
        student=request.user, roadmap_key=roadmap_key, project_key=project_key
    ).first()
    project = {
        "key": project_key,
        "title": f"{node['topic']} project",
        "topic": node["topic"],
        "summary": node["project"],
        "explanation": node.get("explanation", ""),
        "resources": node.get("resources", []),
        "difficulty": "Optional challenge" if node.get("kind") == "optional" else "Core project",
        "steps": [
            ("Plan the smallest useful version", "Write down the main user and the one outcome your first version must support."),
            ("Build the core flow", node["project"]),
            ("Test and refine", "Try the main flow, handle an invalid or empty state, and fix the rough edges you find."),
            ("Share your work", "Add setup steps and screenshots to a README, then publish the project when you are ready."),
        ],
    }
    return render(request, "roadmaps/project_detail.html", {
        "role": "student", "nav_active": "roadmaps", "roadmap": roadmap,
        "roadmap_key": roadmap_key, "project": project, "progress": progress,
    })


@student_required
@require_POST
@transaction.atomic
def project_progress(request, roadmap_key, project_key):
    roadmap = ROADMAPS.get(roadmap_key)
    if roadmap is None or not any(n["key"] == project_key and n.get("project") for n in roadmap["nodes"]):
        raise Http404
    action = request.POST.get("action")
    if action not in {"start", "complete"}:
        raise Http404
    progress, created = RoadmapProjectProgress.objects.get_or_create(
        student=request.user,
        roadmap_key=roadmap_key,
        project_key=project_key,
        defaults={"status": RoadmapProjectProgress.Status.COMPLETED if action == "complete" else RoadmapProjectProgress.Status.STARTED},
    )
    was_completed = not created and progress.status == RoadmapProjectProgress.Status.COMPLETED
    if action == "complete" and not was_completed:
        progress.status = RoadmapProjectProgress.Status.COMPLETED
        progress.save(update_fields=["status", "updated_at"])
        record_activity(request.user)
    elif action == "start" and was_completed:
        progress.status = RoadmapProjectProgress.Status.STARTED
        progress.save(update_fields=["status", "updated_at"])
    return redirect("roadmaps:project_detail", roadmap_key=roadmap_key, project_key=project_key)


@student_required
def guides(request):
    query = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    items = GUIDES
    if query:
        items = [item for item in items if query.casefold() in (item["title"] + " " + item["summary"]).casefold()]
    if category:
        items = [item for item in items if item["category"].casefold() == category.casefold()]
    return render(request, "roadmaps/guides.html", {
        "role": "student", "nav_active": "guides", "guides": items,
        "query": query, "category": category,
        "categories": sorted({item["category"] for item in GUIDES}),
    })


@student_required
def guide_detail(request, guide_slug):
    guide = next((item for item in GUIDES if item["slug"] == guide_slug), None)
    if guide is None:
        raise Http404
    return render(request, "roadmaps/guide_detail.html", {
        "role": "student", "nav_active": "guides", "guide": guide,
    })


@student_required
def newsletters(request):
    subscriptions = set(NewsletterSubscription.objects.filter(student=request.user).values_list("topic", flat=True))
    return render(request, "roadmaps/newsletters.html", {
        "role": "student", "nav_active": "newsletters", "newsletters": NEWSLETTERS,
        "subscriptions": subscriptions,
    })


@student_required
@require_POST
def toggle_newsletter(request, topic):
    if topic not in {item["topic"] for item in NEWSLETTERS}:
        raise Http404
    subscription, created = NewsletterSubscription.objects.get_or_create(student=request.user, topic=topic)
    if not created:
        subscription.delete()
        messages.info(request, "Newsletter subscription removed.")
    else:
        messages.success(request, "You are subscribed to this Growly newsletter.")
    return redirect("roadmaps:newsletters")


@student_required
def certifications(request):
    latest_by_key = {}
    for attempt in SkillCertificationAttempt.objects.filter(student=request.user).order_by("-started_at"):
        latest_by_key.setdefault(attempt.certification_key, attempt)
    items = []
    for key, item in CERTIFICATIONS.items():
        latest = latest_by_key.get(key)
        items.append({
            "key": key, **item,
            "question_count": len(item["questions"]),
            "latest": latest,
        })
    earned_count = sum(1 for item in items if item["latest"] and item["latest"].passed)
    return render(request, "roadmaps/certifications.html", {
        "role": "student", "nav_active": "certifications", "certifications": items,
        "earned_count": earned_count,
        "available_count": len(items) - earned_count,
    })


@student_required
def certification_detail(request, certification_key):
    certification = CERTIFICATIONS.get(certification_key)
    if certification is None:
        raise Http404
    form = CertificationStartForm(initial={
        "certificate_name": request.user.get_full_name().strip() or request.user.first_name or "",
    })
    return render(request, "roadmaps/certification_detail.html", {
        "role": "student", "nav_active": "certifications",
        "certification": certification, "certification_key": certification_key,
        "form": form,
    })


@student_required
@require_POST
@transaction.atomic
def certification_start(request, certification_key):
    certification = CERTIFICATIONS.get(certification_key)
    if certification is None:
        raise Http404
    form = CertificationStartForm(request.POST)
    if not form.is_valid():
        return render(request, "roadmaps/certification_detail.html", {
            "role": "student", "nav_active": "certifications",
            "certification": certification, "certification_key": certification_key,
            "form": form,
        })
    now = timezone.now()
    attempt = SkillCertificationAttempt.objects.create(
        student=request.user,
        certification_key=certification_key,
        certificate_name=form.cleaned_data["certificate_name"],
        started_at=now,
        expires_at=now + timedelta(minutes=certification["duration_minutes"]),
        question_count=len(certification["questions"]),
    )
    return redirect("roadmaps:certification_attempt", attempt_id=attempt.pk)


@student_required
def certification_attempt(request, attempt_id):
    attempt = get_object_or_404(SkillCertificationAttempt, pk=attempt_id, student=request.user)
    certification = CERTIFICATIONS.get(attempt.certification_key)
    if certification is None:
        raise Http404
    if attempt.completed_at:
        return redirect("roadmaps:certification_result", attempt_id=attempt.pk)
    remaining = max(0, int((attempt.expires_at - timezone.now()).total_seconds()))
    if remaining == 0:
        attempt.completed_at = timezone.now()
        attempt.score = 0
        attempt.passed = False
        attempt.save(update_fields=["completed_at", "score", "passed"])
        return redirect("roadmaps:certification_result", attempt_id=attempt.pk)
    questions = [{key: value for key, value in question.items() if key != "answer"} for question in certification["questions"]]
    return render(request, "roadmaps/certification_attempt.html", {
        "role": "student", "nav_active": "certifications", "attempt": attempt,
        "certification": certification, "questions": questions,
        "remaining_seconds": remaining,
    })


@student_required
@require_POST
@transaction.atomic
def certification_submit(request, attempt_id):
    attempt = get_object_or_404(SkillCertificationAttempt, pk=attempt_id, student=request.user)
    certification = CERTIFICATIONS.get(attempt.certification_key)
    if certification is None:
        raise Http404
    if attempt.completed_at:
        return redirect("roadmaps:certification_result", attempt_id=attempt.pk)
    now = timezone.now()
    if now > attempt.expires_at:
        score = 0
    else:
        correct = sum(request.POST.get(question["id"]) == question["answer"] for question in certification["questions"])
        score = round(100 * correct / len(certification["questions"]))
    passed = score >= certification["pass_percent"]
    attempt.score = score
    attempt.passed = passed
    attempt.completed_at = now
    attempt.save(update_fields=["score", "passed", "completed_at"])
    if passed:
        record_activity(request.user)
        messages.success(request, f"You passed {certification['title']}! Your certificate is ready.")
    else:
        messages.info(request, "Assessment submitted. Review the topics and try again when you’re ready.")
    return redirect("roadmaps:certification_result", attempt_id=attempt.pk)


@student_required
def certification_result(request, attempt_id):
    attempt = get_object_or_404(SkillCertificationAttempt, pk=attempt_id, student=request.user, completed_at__isnull=False)
    certification = CERTIFICATIONS.get(attempt.certification_key)
    if certification is None:
        raise Http404
    return render(request, "roadmaps/certification_result.html", {
        "role": "student", "nav_active": "certifications", "attempt": attempt,
        "certification": certification,
    })


@student_required
def certificate(request, certificate_code):
    attempt = get_object_or_404(
        SkillCertificationAttempt, certificate_code=certificate_code, passed=True
    )
    if attempt.student_id != request.user.pk:
        raise Http404
    certification = CERTIFICATIONS.get(attempt.certification_key)
    return render(request, "roadmaps/certificate.html", {
        "role": "student", "nav_active": "certifications",
        "attempt": attempt, "certification": certification,
    })


@student_required
def community_people(request):
    query = request.GET.get("q", "").strip()
    language = request.GET.get("skill", "").strip()
    people = Profile.objects.filter(role=Profile.Role.STUDENT).exclude(user=request.user).select_related("user").prefetch_related("user__skills", "user__projects")
    if query:
        people = people.filter(
            Q(user__first_name__icontains=query)
            | Q(user__last_name__icontains=query)
            | Q(headline__icontains=query)
            | Q(location__icontains=query)
            | Q(user__skills__name__icontains=query)
        )
    if language:
        people = people.filter(user__skills__name__iexact=language)
    people = people.distinct().order_by("user__first_name", "user__last_name")[:60]
    return render(request, "roadmaps/community_people.html", {
        "role": "student", "nav_active": "community", "people": people,
        "query": query, "skill": language,
    })


@student_required
def community_person(request, user_id):
    profile = get_object_or_404(Profile.objects.select_related("user").prefetch_related("user__skills", "user__projects", "user__certifications", "user__work_experiences", "user__education_entries"), user_id=user_id, role=Profile.Role.STUDENT)
    if profile.user_id == request.user.pk:
        return redirect("skillprofile:profile")
    attempts = SkillCertificationAttempt.objects.filter(student=profile.user, passed=True)
    return render(request, "roadmaps/community_person.html", {
        "role": "student", "nav_active": "community", "profile": profile,
        "skills": profile.user.skills.all(), "projects": profile.user.projects.all(),
        "experiences": profile.user.work_experiences.all(),
        "educations": profile.user.education_entries.all(),
        "certifications": list(attempts),
    })


@student_required
def community_problems(request):
    query = request.GET.get("q", "").strip()
    language = request.GET.get("language", "C").strip().upper()
    problems = [problem for problem in CODING_PROBLEMS if problem["language"] == language]
    if query:
        problems = [p for p in problems if query.casefold() in (p["title"] + " " + p["summary"] + " " + p["topic"] + " " + " ".join(p["tags"])).casefold()]
    return render(request, "roadmaps/community_problems.html", {
        "role": "student", "nav_active": "community", "problems": problems,
        "query": query, "language": language,
        "languages": sorted({item["language"] for item in CODING_PROBLEMS}),
    })


@student_required
def community_problem_detail(request, problem_slug):
    problem = next((item for item in CODING_PROBLEMS if item["slug"] == problem_slug), None)
    if problem is None:
        raise Http404
    return render(request, "roadmaps/community_problem_detail.html", {
        "role": "student", "nav_active": "community", "problem": problem,
    })
