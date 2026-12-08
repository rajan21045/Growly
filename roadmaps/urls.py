from django.urls import path

from . import views

app_name = "roadmaps"

urlpatterns = [
    path("", views.index, name="index"),
    path("select/", views.select, name="select"),
    path("<slug:roadmap_key>/", views.detail, name="detail"),
    path("<slug:roadmap_key>/stages/", views.update_stage, name="update_stage"),
]
