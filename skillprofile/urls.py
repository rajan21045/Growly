from django.urls import path

from . import views

app_name = "skillprofile"

urlpatterns = [
    path("", views.skill_profile, name="profile"),
    path("edit/", views.edit_profile, name="edit_profile"),
    path("resume/", views.resume_builder, name="resume"),
    path("experience/add/", views.add_experience, name="add_experience"),
    path("experience/<int:pk>/delete/", views.delete_experience, name="delete_experience"),
    path("education/add/", views.add_education, name="add_education"),
    path("education/<int:pk>/edit/", views.edit_education, name="edit_education"),
    path("education/<int:pk>/delete/", views.delete_education, name="delete_education"),
    path("add/<slug:kind>/", views.add_item, name="add"),
    path("delete/<slug:kind>/<int:pk>/", views.delete_item, name="delete"),
]
