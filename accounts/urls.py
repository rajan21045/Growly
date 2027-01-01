from django.urls import path

from .views import (
    AccountLogoutView,
    EmailLoginView,
    approve_company,
    dashboard,
    register,
    reject_company,
)

app_name = "accounts"

urlpatterns = [
    path("", EmailLoginView.as_view(), name="login"),
    path("register/", register, name="register"),
    path("dashboard/", dashboard, name="dashboard"),
    path("dashboard/companies/<int:pk>/approve/", approve_company, name="approve_company"),
    path("dashboard/companies/<int:pk>/reject/", reject_company, name="reject_company"),
    path("logout/", AccountLogoutView.as_view(), name="logout"),
]
