from uuid import uuid4

from django.conf import settings
from django.db import models
from django.utils import timezone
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


class RoadmapActivity(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="roadmap_activity")
    activity_date = models.DateField(default=timezone.localdate)
    events_count = models.PositiveSmallIntegerField(default=1)

    class Meta:
        ordering = ["-activity_date"]
        constraints = [models.UniqueConstraint(fields=["student", "activity_date"], name="unique_student_activity_day")]
        indexes = [models.Index(fields=["student", "-activity_date"], name="roadmap_activity_day_idx")]

    def __str__(self):
        return f"{self.student} · {self.activity_date}"


class RoadmapProjectProgress(models.Model):
    class Status(models.TextChoices):
        STARTED = "started", "Started"
        COMPLETED = "completed", "Completed"

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="roadmap_projects")
    roadmap_key = models.SlugField(max_length=40)
    project_key = models.SlugField(max_length=60)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.STARTED)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        constraints = [models.UniqueConstraint(fields=["student", "roadmap_key", "project_key"], name="unique_student_roadmap_project")]
        indexes = [models.Index(fields=["student", "roadmap_key", "status"], name="roadmap_project_status_idx")]

    def __str__(self):
        return f"{self.student} · {self.roadmap_key}/{self.project_key}"


class NewsletterSubscription(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="newsletter_subscriptions")
    topic = models.SlugField(max_length=40)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["topic"]
        constraints = [models.UniqueConstraint(fields=["student", "topic"], name="uniq_student_news_topic")]

    def __str__(self):
        return f"{self.student} · {self.topic}"


class SkillCertificationAttempt(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="skill_certification_attempts")
    certification_key = models.SlugField(max_length=40)
    certificate_name = models.CharField(max_length=120)
    certificate_code = models.UUIDField(default=uuid4, unique=True, editable=False)
    started_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField()
    completed_at = models.DateTimeField(null=True, blank=True)
    score = models.PositiveSmallIntegerField(null=True, blank=True)
    question_count = models.PositiveSmallIntegerField()
    passed = models.BooleanField(default=False)

    class Meta:
        ordering = ["-started_at"]
        indexes = [models.Index(fields=["student", "certification_key", "-started_at"], name="cert_attempt_student_idx")]

    def __str__(self):
        return f"{self.certificate_name} · {self.certification_key}"
