from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register_view, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("add/", views.add_donation, name="add_donation"),
    path("donations/", views.donation_list, name="donation_list"),
    path("claim/<int:pk>/", views.claim_donation, name="claim_donation"),
    path("delete/<int:pk>/", views.delete_donation, name="delete_donation"),
]
