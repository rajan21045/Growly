from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models.functions import Lower


class Skill(models.Model):
    class Level(models.IntegerChoices):
        BEGINNER = 1, "Beginner"
        INTERMEDIATE = 2, "Intermediate"
        ADVANCED = 3, "Advanced"

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=60)
    level = models.PositiveSmallIntegerField(choices=Level.choices, default=Level.BEGINNER)
    verified_score = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MaxValueValidator(100)],
        help_text="0-100. Filled in by coding assessments once that module exists.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]
        indexes = [models.Index(fields=["student", "-verified_score"], name="skill_student_score_idx")]
        constraints = [
            models.UniqueConstraint(Lower("name"), "student", name="unique_skill_per_student")
        ]

    def __str__(self):
        return f"{self.name} ({self.get_level_display()})"

    @property
    def is_verified(self):
        return self.verified_score is not None


class Project(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="projects")
    title = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    tech = models.CharField(max_length=200, blank=True, help_text="Comma-separated, e.g. PHP, MySQL")
    url = models.URLField(blank=True, verbose_name="Link")
    image = models.ImageField(upload_to="project_images/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["student", "-created_at"], name="project_student_time_idx")]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech.split(",") if t.strip()]


class Certification(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="certifications"
    )
    name = models.CharField(max_length=150)
    issuer = models.CharField(max_length=120)
    year = models.PositiveSmallIntegerField(validators=[MinValueValidator(1990), MaxValueValidator(2100)])
    url = models.URLField(blank=True, verbose_name="Credential link")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-year", "name"]
        indexes = [models.Index(fields=["student", "-year", "name"], name="cert_student_year_name_idx")]

    def __str__(self):
        return f"{self.name} · {self.issuer}"


class WorkExperience(models.Model):
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="work_experiences")
    title = models.CharField(max_length=120)
    company = models.CharField(max_length=150)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField(blank=True, max_length=1200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_current", "-start_date", "-id"]
        indexes = [models.Index(fields=["student", "-start_date"], name="experience_student_date_idx")]

    def __str__(self):
        return f"{self.title} at {self.company}"


class Education(models.Model):
    class ScoreType(models.TextChoices):
        GPA = "gpa", "GPA"
        CGPA = "cgpa", "CGPA"
        PERCENTAGE = "percentage", "Percentage"
        GRADE = "grade", "Grade"

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="education_entries")
    institution = models.CharField(max_length=180)
    degree = models.CharField(max_length=120, blank=True)
    field_of_study = models.CharField(max_length=140, blank=True)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    is_current = models.BooleanField(default=False)
    score_type = models.CharField(max_length=20, choices=ScoreType.choices, blank=True)
    score = models.CharField(max_length=30, blank=True)
    description = models.TextField(blank=True, max_length=1200)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-is_current", "-start_date", "-id"]
        indexes = [models.Index(fields=["student", "-start_date"], name="education_student_date_idx")]

    def __str__(self):
        return f"{self.degree} at {self.institution}"
