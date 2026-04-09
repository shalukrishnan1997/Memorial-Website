from django.urls import path

from .views import (
    condolence_delete_htmx,
    condolence_list_view,
    condolence_toggle_htmx,
    dashboard_view,
    home_view,
    memorial_create_view,
    memorial_delete_view,
    memorial_manage_view,
    memorial_public_detail_view,
    memorial_update_view,
    memory_create_htmx,
    memory_delete_htmx,
    photo_create_htmx,
    photo_delete_htmx,
    video_create_htmx,
    video_delete_htmx,
)

urlpatterns = [
    path("", home_view, name="home"),
    path("dashboard/", dashboard_view, name="dashboard"),
    path("memorial/create/", memorial_create_view, name="memorial_create"),
    path("memorial/<int:pk>/edit/", memorial_update_view, name="memorial_update"),
    path("memorial/<int:pk>/delete/", memorial_delete_view, name="memorial_delete"),
    path("memorial/<int:pk>/manage/", memorial_manage_view, name="memorial_manage"),
    path("memorial/<int:pk>/condolences/", condolence_list_view, name="condolence_list"),
    path("m/<slug:slug>/", memorial_public_detail_view, name="memorial_public_detail"),
    path("hx/memorial/<int:pk>/memories/add/", memory_create_htmx, name="memory_create_htmx"),
    path(
        "hx/memorial/<int:pk>/memories/<int:memory_id>/delete/",
        memory_delete_htmx,
        name="memory_delete_htmx",
    ),
    path("hx/memorial/<int:pk>/photos/add/", photo_create_htmx, name="photo_create_htmx"),
    path(
        "hx/memorial/<int:pk>/photos/<int:photo_id>/delete/",
        photo_delete_htmx,
        name="photo_delete_htmx",
    ),
    path("hx/memorial/<int:pk>/videos/add/", video_create_htmx, name="video_create_htmx"),
    path(
        "hx/memorial/<int:pk>/videos/<int:video_id>/delete/",
        video_delete_htmx,
        name="video_delete_htmx",
    ),
    path(
        "hx/memorial/<int:pk>/condolences/<int:condolence_id>/toggle/",
        condolence_toggle_htmx,
        name="condolence_toggle_htmx",
    ),
    path(
        "hx/memorial/<int:pk>/condolences/<int:condolence_id>/delete/",
        condolence_delete_htmx,
        name="condolence_delete_htmx",
    ),
]
