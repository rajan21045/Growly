from django.contrib.auth import get_user_model
from django.test import TestCase

from accounts.models import Profile
from internships.forms import ApplicationUpdateForm
from internships.models import Application, Company, Internship


class ApplicationStageTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.student = user_model.objects.create_user(
            username="student@example.com",
            email="student@example.com",
            password="Bright-River-47!",
        )
        Profile.objects.create(user=self.student, role=Profile.Role.STUDENT)
        company_owner = user_model.objects.create_user(
            username="company@example.com",
            email="company@example.com",
            password="Bright-River-47!",
        )
        Profile.objects.create(user=company_owner, role=Profile.Role.COMPANY)
        company = Company.objects.create(
            owner=company_owner,
            name="Growly Labs",
            is_approved=True,
        )
        internship = Internship.objects.create(
            company=company,
            title="Python Intern",
        )
        self.application = Application.objects.create(
            student=self.student,
            internship=internship,
        )

    def test_application_accepts_the_next_pipeline_stage(self):
        form = ApplicationUpdateForm(
            {"stage": Application.Stage.TEST_ASSIGNED, "test_score": ""},
            instance=self.application,
        )
        self.assertTrue(form.is_valid(), form.errors)

    def test_application_rejects_skipped_pipeline_stage(self):
        form = ApplicationUpdateForm(
            {"stage": Application.Stage.INTERVIEW, "test_score": ""},
            instance=self.application,
        )
        self.assertFalse(form.is_valid())
        self.assertIn("cannot move", str(form.errors))
