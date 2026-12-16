from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from accounts.models import Profile
from internships.models import Company, Internship

from .content import (
    ROADMAP_ORDER,
    ROADMAPS,
    build_diagram_data,
    calculate_roadmap_progress,
    recommend_roadmaps,
)
from .models import RoadmapProgress


class RoadmapAccessTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.student = user_model.objects.create_user(
            username="student@example.com",
            email="student@example.com",
            password="Strong-Pass-42!",
        )
        Profile.objects.create(user=self.student, role=Profile.Role.STUDENT)
        self.company = user_model.objects.create_user(
            username="company@example.com",
            email="company@example.com",
            password="Strong-Pass-42!",
        )
        Profile.objects.create(user=self.company, role=Profile.Role.COMPANY)

    def test_roadmaps_require_login(self):
        response = self.client.get(reverse("roadmaps:index"))
        self.assertRedirects(
            response, f"{reverse('accounts:login')}?next={reverse('roadmaps:index')}"
        )

    def test_non_students_cannot_access_roadmaps_or_change_progress(self):
        self.client.force_login(self.company)
        response = self.client.get(reverse("roadmaps:index"))
        self.assertRedirects(response, reverse("accounts:dashboard"))
        response = self.client.post(
            reverse("roadmaps:select"), {"roadmap_key": "frontend-web"}
        )
        self.assertRedirects(response, reverse("accounts:dashboard"))
        self.assertFalse(RoadmapProgress.objects.filter(student=self.company).exists())

    def test_roadmap_pages_render_visual_diagram_legend_and_controls(self):
        self.client.force_login(self.student)
        index_resp = self.client.get(reverse("roadmaps:index"))
        self.assertEqual(index_resp.status_code, 200)
        self.assertContains(index_resp, "Frontend Web Development")
        self.assertContains(index_resp, "Backend Web Development")
        self.assertContains(index_resp, "Full-Stack Web Development")
        self.assertContains(index_resp, "Mobile App Development")
        self.assertContains(index_resp, "roadmap-other-paths")
        self.assertContains(index_resp, "A PLACE TO START")
        self.assertContains(index_resp, "Make this my path")
        self.assertContains(index_resp, "Core milestones")
        self.assertNotContains(index_resp, "roadmap-grid")
        self.assertNotContains(index_resp, "<svg class=\"roadmap-svg\"")

        for key in ROADMAP_ORDER:
            detail_resp = self.client.get(reverse("roadmaps:detail", args=[key]))
            self.assertEqual(detail_resp.status_code, 200)
            self.assertContains(detail_resp, ROADMAPS[key]["title"])
            self.assertContains(detail_resp, "roadmap-detail-main")
            self.assertContains(detail_resp, "<svg class=\"roadmap-svg\"")
            self.assertContains(detail_resp, "Alternative choice (pick one)")
            self.assertContains(detail_resp, "Show optional branches")
            self.assertContains(detail_resp, "data-zoom-in")
            self.assertContains(detail_resp, "data-progress-total-done")
            self.assertContains(detail_resp, 'aria-label="Fit roadmap to width"')
            self.assertContains(detail_resp, "roadmap-nodes-data")

    def test_student_selects_and_tracks_topic_progress_across_requests(self):
        self.client.force_login(self.student)
        select_url = reverse("roadmaps:select")
        response = self.client.post(select_url, {"roadmap_key": "frontend-web"})
        self.assertRedirects(response, reverse("roadmaps:detail", args=["frontend-web"]))
        index = self.client.get(reverse("roadmaps:index"))
        self.assertContains(index, "YOUR CURRENT PATH")
        self.assertContains(index, "Start learning")
        dashboard = self.client.get(reverse("accounts:dashboard"))
        self.assertContains(dashboard, "Frontend Web Development")

        node_key = "internet-basics"
        response = self.client.post(
            reverse("roadmaps:update_stage", args=["frontend-web"]),
            {"stage_key": node_key, "completed": "true"},
        )
        self.assertRedirects(response, reverse("roadmaps:detail", args=["frontend-web"]))
        self.assertContains(self.client.get(reverse("roadmaps:index")), "Continue learning")

        progress = RoadmapProgress.objects.get(
            student=self.student, roadmap_key="frontend-web"
        )
        self.assertTrue(progress.is_selected)
        self.assertEqual(progress.completed_stages, [node_key])

        self.client.logout()
        self.client.force_login(self.student)
        response = self.client.get(reverse("roadmaps:detail", args=["frontend-web"]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "17%")
        self.assertContains(response, "Mark as not complete")

    def test_ajax_topic_toggle_returns_json_and_persists(self):
        self.client.force_login(self.student)
        self.client.get(reverse("roadmaps:detail", args=["frontend-web"]))

        response = self.client.post(
            reverse("roadmaps:update_stage", args=["frontend-web"]),
            {"stage_key": "react", "completed": "true"},
            HTTP_X_REQUESTED_WITH="XMLHttpRequest",
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertTrue(payload["ok"])
        self.assertTrue(payload["completed"])
        self.assertEqual(payload["progress"]["core_done"], 1)
        self.assertEqual(payload["progress"]["completed_keys"], ["react"])

    def test_choice_group_completes_core_without_learning_all_alternatives(self):
        stats = calculate_roadmap_progress(
            ROADMAPS["frontend-web"],
            ["internet-basics", "html", "css", "javascript", "git-github", "react"],
        )
        self.assertEqual(stats["core_done"], 6)
        self.assertEqual(stats["core_total"], 6)
        self.assertEqual(stats["percent"], 100)

        mobile_stats = calculate_roadmap_progress(
            ROADMAPS["mobile-apps"],
            [
                "mobile-foundations",
                "flutter-dart",
                "flutter-ui",
                "mobile-data-apis",
                "mobile-testing-release",
            ],
        )
        self.assertEqual(mobile_stats["core_done"], 5)
        self.assertEqual(mobile_stats["core_total"], 5)
        self.assertEqual(mobile_stats["percent"], 100)

    def test_student_cannot_change_another_students_progress(self):
        other = get_user_model().objects.create_user(
            username="other@example.com",
            email="other@example.com",
            password="Strong-Pass-42!",
        )
        Profile.objects.create(user=other, role=Profile.Role.STUDENT)
        RoadmapProgress.objects.create(
            student=other,
            roadmap_key="frontend-web",
            completed_stages=["internet-basics"],
        )
        self.client.force_login(self.student)
        response = self.client.post(
            reverse("roadmaps:update_stage", args=["frontend-web"]),
            {"stage_key": "html", "completed": "true"},
        )
        self.assertEqual(response.status_code, 404)
        other_progress = RoadmapProgress.objects.get(
            student=other, roadmap_key="frontend-web"
        )
        self.assertEqual(other_progress.completed_stages, ["internet-basics"])

    def test_invalid_stage_is_rejected(self):
        self.client.force_login(self.student)
        self.client.post(reverse("roadmaps:select"), {"roadmap_key": "frontend-web"})
        response = self.client.post(
            reverse("roadmaps:update_stage", args=["frontend-web"]),
            {"stage_key": "not-a-stage", "completed": "true"},
        )
        self.assertRedirects(response, reverse("roadmaps:detail", args=["frontend-web"]))
        progress = RoadmapProgress.objects.get(
            student=self.student, roadmap_key="frontend-web"
        )
        self.assertEqual(progress.completed_stages, [])

    def test_diagram_nodes_and_direct_edges_are_valid(self):
        for key, roadmap in ROADMAPS.items():
            diagram = build_diagram_data(roadmap, [])
            nodes = diagram["nodes"]
            node_map = {node["key"]: node for node in nodes}
            group_map = {
                group["key"]: group
                for group in roadmap.get("groups", [])
                if group.get("key")
            }
            edge_map = {
                (edge.get("from", edge.get("from_group")), edge["to"]): edge
                for edge in roadmap["edges"]
            }
            width = diagram["canvas"]["width"]
            height = diagram["canvas"]["height"]
            for node in nodes:
                self.assertGreaterEqual(node["x"], 0, f"{key}:{node['key']}")
                self.assertLessEqual(node["x"] + node["w"], width, f"{key}:{node['key']}")
                self.assertGreaterEqual(node["y"], 0, f"{key}:{node['key']}")
                self.assertLessEqual(node["y"] + node["h"], height, f"{key}:{node['key']}")
            for idx, first in enumerate(nodes):
                for second in nodes[idx + 1 :]:
                    overlap_x = first["x"] < second["x"] + second["w"] and first["x"] + first["w"] > second["x"]
                    overlap_y = first["y"] < second["y"] + second["h"] and first["y"] + first["h"] > second["y"]
                    self.assertFalse(
                        overlap_x and overlap_y,
                        f"Overlapping boxes in {key}: {first['key']} & {second['key']}",
                    )
            for edge in diagram["edges"]:
                tokens = edge["path"].split()
                self.assertEqual(len(tokens), 6, f"{key}:{edge['from']}->{edge['to']}")
                self.assertEqual(tokens[0], "M")
                self.assertEqual(tokens[3], "L")
                raw_edge = edge_map[(edge["from"], edge["to"])]
                source = (
                    group_map[raw_edge["from_group"]]
                    if raw_edge.get("from_group")
                    else node_map[edge["from"]]
                )
                target = node_map[edge["to"]]
                expected_start = (
                    source["x"] + source["w"] if raw_edge.get("from_side") == "right"
                    else source["x"] if raw_edge.get("from_side") == "left"
                    else source["x"] + source["w"] / 2,
                    source["y"] + source["h"] / 2
                    if raw_edge.get("from_side") in ("left", "right")
                    else source["y"] + source["h"],
                )
                expected_end = (
                    target["x"] if raw_edge.get("to_side") == "left"
                    else target["x"] + target["w"] if raw_edge.get("to_side") == "right"
                    else target["x"] + target["w"] / 2,
                    target["y"] + target["h"] / 2
                    if raw_edge.get("to_side") in ("left", "right")
                    else target["y"],
                )
                actual_start = (float(tokens[1]), float(tokens[2]))
                actual_end = (float(tokens[4]), float(tokens[5]))
                for actual, expected in zip(actual_start + actual_end, expected_start + expected_end):
                    self.assertAlmostEqual(actual, expected)

    def test_choice_branches_use_independent_direct_arrows(self):
        diagram = build_diagram_data(ROADMAPS["frontend-web"], [])
        choice_edges = [
            edge
            for edge in diagram["edges"]
            if edge["from"] == "git-github" and edge["style"] == "choice"
        ]
        self.assertEqual(len(choice_edges), 3)
        self.assertEqual(len({edge["path"] for edge in choice_edges}), 3)
        follow_up_edges = [
            edge for edge in diagram["edges"] if edge["to"] == "build-testing"
        ]
        self.assertEqual(len(follow_up_edges), 1)
        self.assertEqual(follow_up_edges[0]["from_group"], "frontend-frameworks")

    def test_internship_skills_recommend_relevant_roadmap_first(self):
        fe_recs = recommend_roadmaps(["HTML5", "CSS3", "JS"])
        self.assertTrue(fe_recs)
        self.assertEqual(fe_recs[0]["key"], "frontend-web")

        mobile_recs = recommend_roadmaps(["Kotlin", "Android", "Jetpack Compose"])
        self.assertTrue(mobile_recs)
        self.assertEqual(mobile_recs[0]["key"], "mobile-apps")

    def test_internship_detail_shows_relevant_roadmap_to_students(self):
        company_user = get_user_model().objects.create_user(
            username="employer@example.com",
            email="employer@example.com",
            password="Strong-Pass-42!",
        )
        Profile.objects.create(user=company_user, role=Profile.Role.COMPANY)
        company = Company.objects.create(
            owner=company_user, name="Growly Labs", is_approved=True
        )
        internship = Internship.objects.create(
            company=company,
            title="Frontend Intern",
            skills="HTML, CSS, JavaScript",
        )

        self.client.force_login(self.student)
        response = self.client.get(reverse("internships:detail", args=[internship.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Roadmaps for these skills")
        self.assertContains(response, "Frontend Web Development")
