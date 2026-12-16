from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse

from accounts.models import Profile

from .models import Project, Skill


class SkillProfileViewTests(TestCase):
    def test_student_can_edit_profile_details(self):
        user = get_user_model().objects.create_user(
            username="profile-editor@example.com",
            email="profile-editor@example.com",
            password="Bright-River-47!",
            first_name="Alex",
        )
        profile = Profile.objects.create(user=user, role=Profile.Role.STUDENT)
        self.client.force_login(user)

        response = self.client.post(
            reverse("skillprofile:edit_profile"),
            {
                "first_name": "Alexandra",
                "last_name": "Builder",
                "headline": "BCA student & Flutter developer",
                "location": "Gaidakot, Nepal",
                "bio": "I build useful mobile and web apps.",
                "is_open_to_work": "",
            },
        )

        self.assertRedirects(response, reverse("skillprofile:profile"))
        user.refresh_from_db()
        profile.refresh_from_db()
        self.assertEqual(user.get_full_name(), "Alexandra Builder")
        self.assertEqual(profile.headline, "BCA student & Flutter developer")
        self.assertEqual(profile.location, "Gaidakot, Nepal")
        self.assertEqual(profile.bio, "I build useful mobile and web apps.")
        self.assertFalse(profile.is_open_to_work)

        page = self.client.get(reverse("skillprofile:profile"))
        self.assertContains(page, "I build useful mobile and web apps.")
        self.assertContains(page, "Not currently looking")

    def test_project_upload_is_saved_and_rendered(self):
        user = get_user_model().objects.create_user(
            username="uploader@example.com",
            email="uploader@example.com",
            password="Bright-River-47!",
        )
        Profile.objects.create(user=user, role=Profile.Role.STUDENT)
        self.client.force_login(user)

        gif = (
            b"GIF89a"
            b"\x01\x00\x01\x00\x80\x00\x00"
            b"\xff\xff\xff\x00\x00\x00,"
            b"\x00\x00\x00\x00\x01\x00\x01\x00\x00"
            b"\x02\x02D\x01\x00;"
        )
        response = self.client.post(
            reverse("skillprofile:add", args=["project"]),
            {
                "title": "Uploaded Project",
                "description": "A project with a preview image.",
                "tech": "Django",
                "url": "https://example.com/project",
                "image": SimpleUploadedFile("preview.gif", gif, content_type="image/gif"),
            },
        )

        self.assertRedirects(response, reverse("skillprofile:profile"))
        project = Project.objects.get(student=user, title="Uploaded Project")
        self.assertTrue(project.image)

        page = self.client.get(reverse("skillprofile:profile"))
        self.assertContains(page, project.image.url)

    def test_portfolio_showcase_renders_student_content(self):
        user = get_user_model().objects.create_user(
            username="builder@example.com",
            email="builder@example.com",
            password="Bright-River-47!",
            first_name="Alex",
        )
        Profile.objects.create(user=user, role=Profile.Role.STUDENT)
        Skill.objects.create(student=user, name="Flutter", level=3)
        Project.objects.create(
            student=user,
            title="Growly Mobile",
            description="A practical internship discovery app.",
            tech="Flutter, Dart",
            url="https://example.com/growly",
        )

        self.client.force_login(user)
        response = self.client.get(reverse("skillprofile:profile"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "What I have shipped.")
        self.assertContains(response, "Growly Mobile")
        self.assertContains(response, "Flutter")
        self.assertContains(response, "/static/css/skillprofile.css?v=5")
