from smtplib import SMTPException
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase
from django.urls import reverse

from internships.models import Company, Internship
from skillprofile.models import Skill

from .models import Profile


class AccountFlowTests(TestCase):
    def test_registration_creates_account_and_logs_user_in(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "full_name": "Alex Student",
                "email": "alex@example.com",
                "role": Profile.Role.STUDENT,
                "password1": "Bright-River-47!",
                "password2": "Bright-River-47!",
            },
        )

        self.assertRedirects(response, reverse("accounts:dashboard"))
        user = get_user_model().objects.get(email="alex@example.com")
        self.assertTrue(user.check_password("Bright-River-47!"))
        self.assertEqual(user.profile.role, Profile.Role.STUDENT)
        self.assertIn("_auth_user_id", self.client.session)
        self.assertEqual(len(mail.outbox), 1)
        self.assertEqual(mail.outbox[0].subject, "Welcome to Growly")
        self.assertEqual(mail.outbox[0].to, ["alex@example.com"])
        self.assertIn("Hi Alex Student", mail.outbox[0].body)
        self.assertIn("Your student account is ready.", mail.outbox[0].body)
        self.assertIn(
            "http://testserver/dashboard/",
            mail.outbox[0].body,
        )

    def test_company_registration_sends_company_specific_welcome_email(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "full_name": "Acme Hiring",
                "email": "hiring@example.com",
                "role": Profile.Role.COMPANY,
                "password1": "Bright-River-47!",
                "password2": "Bright-River-47!",
            },
        )

        self.assertRedirects(response, reverse("accounts:dashboard"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Your company account is ready.", mail.outbox[0].body)
        self.assertIn("Our team will review and approve it.", mail.outbox[0].body)
        self.assertNotIn("Your student account is ready.", mail.outbox[0].body)

    @patch("accounts.views.send_mail", side_effect=SMTPException("SMTP unavailable"))
    def test_registration_succeeds_when_welcome_email_cannot_be_sent(self, send_mail_mock):
        with self.assertLogs("accounts.views", level="ERROR"):
            response = self.client.post(
                reverse("accounts:register"),
                {
                    "full_name": "Alex Student",
                    "email": "alex@example.com",
                    "role": Profile.Role.STUDENT,
                    "password1": "Bright-River-47!",
                    "password2": "Bright-River-47!",
                },
                follow=True,
            )

        self.assertEqual(response.redirect_chain, [(reverse("accounts:dashboard"), 302)])
        self.assertTrue(get_user_model().objects.filter(email="alex@example.com").exists())
        self.assertIn("_auth_user_id", self.client.session)
        send_mail_mock.assert_called_once()
        self.assertContains(response, "welcome email")

    def test_registration_rejects_duplicate_email_without_case_sensitivity(self):
        get_user_model().objects.create_user(
            username="alex@example.com",
            email="alex@example.com",
            password="Bright-River-47!",
        )

        response = self.client.post(
            reverse("accounts:register"),
            {
                "full_name": "Another Alex",
                "email": "ALEX@EXAMPLE.COM",
                "role": Profile.Role.COMPANY,
                "password1": "Bright-River-47!",
                "password2": "Bright-River-47!",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "An account with this email already exists.")
        self.assertEqual(mail.outbox, [])

    def test_login_uses_email_and_password(self):
        get_user_model().objects.create_user(
            username="alex@example.com",
            email="alex@example.com",
            password="Bright-River-47!",
        )

        response = self.client.post(
            reverse("accounts:login"),
            {"email": "alex@example.com", "password": "Bright-River-47!"},
        )

        self.assertRedirects(response, reverse("accounts:dashboard"))

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse("accounts:dashboard"))

        self.assertRedirects(
            response,
            f"{reverse('accounts:login')}?next={reverse('accounts:dashboard')}",
        )

    def test_dashboard_supports_admin_without_a_role_profile(self):
        admin = get_user_model().objects.create_superuser(
            username="admin@example.com",
            email="admin@example.com",
            password="Bright-River-47!",
        )
        self.client.force_login(admin)

        response = self.client.get(reverse("accounts:dashboard"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Administrator account")

    def test_admin_can_approve_and_reject_company_profiles(self):
        admin = get_user_model().objects.create_superuser(
            username="admin@example.com",
            email="admin@example.com",
            password="Bright-River-47!",
        )
        owner = get_user_model().objects.create_user(
            username="owner@example.com",
            email="owner@example.com",
            password="Bright-River-47!",
        )
        approved = Company.objects.create(owner=owner, name="Approved Co")
        second_owner = get_user_model().objects.create_user(
            username="second@example.com",
            email="second@example.com",
            password="Bright-River-47!",
        )
        rejected = Company.objects.create(owner=second_owner, name="Rejected Co")
        self.client.force_login(admin)

        response = self.client.post(
            reverse("accounts:approve_company", args=[approved.pk]),
        )
        self.assertRedirects(response, reverse("accounts:dashboard"))
        approved.refresh_from_db()
        self.assertTrue(approved.is_approved)

        response = self.client.post(
            reverse("accounts:reject_company", args=[rejected.pk]),
        )
        self.assertRedirects(response, reverse("accounts:dashboard"))
        self.assertFalse(Company.objects.filter(pk=rejected.pk).exists())


class DashboardSkillMatchTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.student = user_model.objects.create_user(
            username="student@example.com",
            email="student@example.com",
            password="Bright-River-47!",
        )
        Profile.objects.create(user=self.student, role=Profile.Role.STUDENT)

        company_user = user_model.objects.create_user(
            username="company@example.com",
            email="company@example.com",
            password="Bright-River-47!",
        )
        Profile.objects.create(user=company_user, role=Profile.Role.COMPANY)
        self.company = Company.objects.create(
            owner=company_user, name="Growly Labs", is_approved=True
        )

    def test_dashboard_prompts_for_skills_when_skill_profile_empty(self):
        Internship.objects.create(
            company=self.company,
            title="Frontend Intern",
            skills="HTML, CSS, JavaScript",
        )
        self.client.force_login(self.student)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Add skills to see match %")
        self.assertNotContains(response, "% match")

    def test_dashboard_matches_and_sorts_internships_using_skill_profile(self):
        low_match = Internship.objects.create(
            company=self.company,
            title="Backend Intern",
            skills="Python, Django, PostgreSQL, Docker",
        )
        high_match = Internship.objects.create(
            company=self.company,
            title="Frontend Intern",
            skills="HTML, CSS, JavaScript",
        )

        Skill.objects.create(student=self.student, name="HTML5")
        Skill.objects.create(student=self.student, name="JS")
        Skill.objects.create(student=self.student, name="Python")

        self.client.force_login(self.student)
        response = self.client.get(reverse("accounts:dashboard"))
        self.assertEqual(response.status_code, 200)

        recommended = response.context["recommended"]
        self.assertEqual([item["id"] for item in recommended], [high_match.id, low_match.id])
        self.assertEqual(recommended[0]["match"], 67)
        self.assertEqual(recommended[1]["match"], 25)
        self.assertContains(response, "67% match")
        self.assertContains(response, "25% match")
