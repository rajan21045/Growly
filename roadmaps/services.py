from datetime import timedelta

from django.db.models import F
from django.utils import timezone

from .models import RoadmapActivity


def record_activity(student, activity_date=None):
    activity_date = activity_date or timezone.localdate()
    _, created = RoadmapActivity.objects.get_or_create(
        student=student,
        activity_date=activity_date,
        defaults={"events_count": 1},
    )
    if not created:
        RoadmapActivity.objects.filter(student=student, activity_date=activity_date).update(
            events_count=F("events_count") + 1
        )


def activity_summary(student, today=None):
    today = today or timezone.localdate()
    rows = list(RoadmapActivity.objects.filter(student=student).values_list("activity_date", "events_count"))
    counts = dict(rows)
    dates = set(counts)

    active_from = today - timedelta(days=364)
    recent = {day: count for day, count in counts.items() if active_from <= day <= today}
    cursor = today if today in dates else today - timedelta(days=1)
    current = 0
    while cursor in dates:
        current += 1
        cursor -= timedelta(days=1)

    longest = 0
    run = 0
    previous = None
    for day in sorted(dates):
        run = run + 1 if previous and day == previous + timedelta(days=1) else 1
        longest = max(longest, run)
        previous = day

    calendar_start = active_from - timedelta(days=active_from.weekday())
    calendar = []
    for offset in range(53 * 7):
        day = calendar_start + timedelta(days=offset)
        count = recent.get(day, 0)
        level = 0 if count == 0 else 1 if count == 1 else 2 if count < 4 else 3
        calendar.append({"date": day, "count": count, "level": level, "outside": day > today or day < active_from})

    return {"current": current, "longest": longest, "days": calendar, "active_days": len(recent)}
