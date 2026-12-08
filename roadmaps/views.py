from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from accounts.models import Profile

from .content import (
    ROADMAP_ORDER,
    ROADMAPS,
    build_diagram_data,
    calculate_roadmap_progress,
)
from .forms import RoadmapSelectionForm, StageCompletionForm
from .models import RoadmapProgress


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
    }


@student_required
def index(request):
    cards, selected_key, _ = _roadmap_cards(request.user)
    requested_key = request.GET.get("path", "")
    active_key = (
        requested_key
        if requested_key in ROADMAPS
        else (selected_key or ROADMAP_ORDER[0])
    )
    ctx = _detail_context(request.user, active_key, cards=cards)
    ctx["is_index"] = True
    return render(request, "roadmaps/index.html", ctx)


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
    if is_completed:
        completed.add(stage_key)
    else:
        completed.discard(stage_key)

    valid_keys = {node["key"] for node in roadmap["nodes"]}
    progress.completed_stages = sorted(completed & valid_keys)
    progress.save(update_fields=["completed_stages", "updated_at"])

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
