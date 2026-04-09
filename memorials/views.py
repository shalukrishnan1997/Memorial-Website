from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CondolenceForm, MemorialForm, MemorialPhotoForm, MemorialVideoForm, MemoryItemForm
from .models import CondolenceMessage, Memorial, MemorialPhoto, MemorialVideo, MemoryItem


def home_view(request):
    featured_memorials = Memorial.objects.filter(status=Memorial.STATUS_PUBLISHED)[:6]
    return render(request, "memorials/home.html", {"featured_memorials": featured_memorials})


@login_required
def dashboard_view(request):
    query = request.GET.get("q", "")
    memorials = (
        Memorial.objects.filter(owner=request.user)
        .annotate(
            memories_count=Count("memories"),
            photos_count=Count("photos"),
            videos_count=Count("videos"),
            condolences_count=Count("condolences"),
        )
        .order_by("-updated_at")
    )
    if query:
        memorials = memorials.filter(full_name__icontains=query)
    return render(request, "memorials/dashboard.html", {"memorials": memorials, "query": query})


@login_required
def memorial_create_view(request):
    form = MemorialForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        memorial = form.save(commit=False)
        memorial.owner = request.user
        memorial.save()
        return redirect("memorial_manage", pk=memorial.pk)
    return render(request, "memorials/memorial_form.html", {"form": form, "title": "Create Memorial"})


def _owner_memorial(request, pk):
    return get_object_or_404(Memorial, pk=pk, owner=request.user)


@login_required
def memorial_update_view(request, pk):
    memorial = _owner_memorial(request, pk)
    form = MemorialForm(request.POST or None, request.FILES or None, instance=memorial)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("memorial_manage", pk=memorial.pk)
    return render(request, "memorials/memorial_form.html", {"form": form, "title": "Edit Memorial"})


@login_required
def memorial_delete_view(request, pk):
    memorial = _owner_memorial(request, pk)
    if request.method == "POST":
        memorial.delete()
        return redirect("dashboard")
    return render(request, "memorials/memorial_delete_confirm.html", {"memorial": memorial})


@login_required
def memorial_manage_view(request, pk):
    memorial = _owner_memorial(request, pk)
    memories = memorial.memories.all()
    category = request.GET.get("category", "")
    if category:
        memories = memories.filter(category=category)
    sort = request.GET.get("sort", "latest")
    if sort == "oldest":
        memories = memories.order_by("memory_date", "created_at")

    context = {
        "memorial": memorial,
        "memories": memories,
        "memory_form": MemoryItemForm(),
        "photo_form": MemorialPhotoForm(),
        "video_form": MemorialVideoForm(),
        "categories": MemoryItem.CATEGORY_CHOICES,
        "selected_category": category,
        "sort": sort,
    }
    return render(request, "memorials/memorial_manage.html", context)


@login_required
def memory_create_htmx(request, pk):
    memorial = _owner_memorial(request, pk)
    if request.method != "POST":
        raise Http404
    form = MemoryItemForm(request.POST, request.FILES)
    if form.is_valid():
        memory = form.save(commit=False)
        memory.memorial = memorial
        memory.save()
    memories = memorial.memories.all()
    return render(request, "partials/memory_list.html", {"memorial": memorial, "memories": memories})


@login_required
def memory_delete_htmx(request, pk, memory_id):
    memorial = _owner_memorial(request, pk)
    memory = get_object_or_404(MemoryItem, id=memory_id, memorial=memorial)
    if request.method == "POST":
        memory.delete()
    memories = memorial.memories.all()
    return render(request, "partials/memory_list.html", {"memorial": memorial, "memories": memories})


@login_required
def photo_create_htmx(request, pk):
    memorial = _owner_memorial(request, pk)
    if request.method != "POST":
        raise Http404
    form = MemorialPhotoForm(request.POST, request.FILES)
    if form.is_valid():
        photo = form.save(commit=False)
        photo.memorial = memorial
        photo.save()
    return render(request, "partials/photo_list.html", {"memorial": memorial})


@login_required
def photo_delete_htmx(request, pk, photo_id):
    memorial = _owner_memorial(request, pk)
    photo = get_object_or_404(MemorialPhoto, id=photo_id, memorial=memorial)
    if request.method == "POST":
        photo.delete()
    return render(request, "partials/photo_list.html", {"memorial": memorial})


@login_required
def video_create_htmx(request, pk):
    memorial = _owner_memorial(request, pk)
    if request.method != "POST":
        raise Http404
    form = MemorialVideoForm(request.POST, request.FILES)
    if form.is_valid():
        video = form.save(commit=False)
        video.memorial = memorial
        video.save()
    return render(request, "partials/video_list.html", {"memorial": memorial})


@login_required
def video_delete_htmx(request, pk, video_id):
    memorial = _owner_memorial(request, pk)
    video = get_object_or_404(MemorialVideo, id=video_id, memorial=memorial)
    if request.method == "POST":
        video.delete()
    return render(request, "partials/video_list.html", {"memorial": memorial})


def memorial_public_detail_view(request, slug):
    memorial = get_object_or_404(Memorial, slug=slug, status=Memorial.STATUS_PUBLISHED)
    condolences = memorial.condolences.filter(is_approved=True)
    form = CondolenceForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        condolence = form.save(commit=False)
        condolence.memorial = memorial
        condolence.save()
        return redirect(memorial.get_absolute_url())
    return render(
        request,
        "memorials/memorial_public_detail.html",
        {"memorial": memorial, "condolences": condolences, "form": form},
    )


@login_required
def condolence_list_view(request, pk):
    memorial = _owner_memorial(request, pk)
    return render(request, "memorials/condolence_list.html", {"memorial": memorial})


@login_required
def condolence_toggle_htmx(request, pk, condolence_id):
    memorial = _owner_memorial(request, pk)
    condolence = get_object_or_404(CondolenceMessage, id=condolence_id, memorial=memorial)
    if request.method == "POST":
        condolence.is_approved = not condolence.is_approved
        condolence.save(update_fields=["is_approved"])
    return render(request, "partials/condolence_table.html", {"memorial": memorial})


@login_required
def condolence_delete_htmx(request, pk, condolence_id):
    memorial = _owner_memorial(request, pk)
    condolence = get_object_or_404(CondolenceMessage, id=condolence_id, memorial=memorial)
    if request.method == "POST":
        condolence.delete()
    return render(request, "partials/condolence_table.html", {"memorial": memorial})
from django.shortcuts import render

# Create your views here.
