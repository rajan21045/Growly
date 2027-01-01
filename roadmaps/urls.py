from django.urls import path

from . import views

app_name = "roadmaps"

urlpatterns = [
    path("", views.index, name="index"),
    path("select/", views.select, name="select"),
    path("guides/", views.guides, name="guides"),
    path("guides/<slug:guide_slug>/", views.guide_detail, name="guide_detail"),
    path("newsletters/", views.newsletters, name="newsletters"),
    path("newsletters/<slug:topic>/toggle/", views.toggle_newsletter, name="toggle_newsletter"),
    path("certifications/", views.certifications, name="certifications"),
    path("certifications/<slug:certification_key>/", views.certification_detail, name="certification_detail"),
    path("certifications/<slug:certification_key>/start/", views.certification_start, name="certification_start"),
    path("certifications/attempt/<int:attempt_id>/", views.certification_attempt, name="certification_attempt"),
    path("certifications/attempt/<int:attempt_id>/submit/", views.certification_submit, name="certification_submit"),
    path("certifications/attempt/<int:attempt_id>/result/", views.certification_result, name="certification_result"),
    path("certificates/<uuid:certificate_code>/", views.certificate, name="certificate"),
    path("community/people/", views.community_people, name="community_people"),
    path("community/people/<int:user_id>/", views.community_person, name="community_person"),
    path("community/problems/", views.community_problems, name="community_problems"),
    path("community/problems/<slug:problem_slug>/", views.community_problem_detail, name="community_problem_detail"),
    path("<slug:roadmap_key>/projects/", views.projects, name="projects"),
    path("<slug:roadmap_key>/projects/<slug:project_key>/", views.project_detail, name="project_detail"),
    path("<slug:roadmap_key>/projects/<slug:project_key>/progress/", views.project_progress, name="project_progress"),
    path("<slug:roadmap_key>/", views.detail, name="detail"),
    path("<slug:roadmap_key>/stages/", views.update_stage, name="update_stage"),
]
