from django.conf import settings
from django.db import models
from django.db.models import Q

from .content import ROADMAP_CHOICES


class RoadmapProgress(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="roadmap_progress",
    )
    roadmap_key = models.SlugField(max_length=40, choices=ROADMAP_CHOICES)
    completed_stages = models.JSONField(default=list, blank=True)
    is_selected = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["roadmap_key"]
        constraints = [
            models.UniqueConstraint(
                fields=["student", "roadmap_key"], name="unique_student_roadmap_progress"
            ),
            models.UniqueConstraint(
                fields=["student"],
                condition=Q(is_selected=True),
                name="unique_selected_roadmap_per_student",
            ),
        ]

    def __str__(self):
        return f"{self.student} · {self.roadmap_key}"
