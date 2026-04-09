from django.contrib.auth import views as auth_views
from django.urls import path

from .views import UserLoginView, profile_view, register_view

urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", profile_view, name="profile"),
]
