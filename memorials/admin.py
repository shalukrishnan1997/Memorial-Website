from django.contrib import admin

from .models import CondolenceMessage, Memorial, MemorialPhoto, MemorialVideo, MemoryItem


class MemoryInline(admin.TabularInline):
    model = MemoryItem
    extra = 0


class PhotoInline(admin.TabularInline):
    model = MemorialPhoto
    extra = 0


class VideoInline(admin.TabularInline):
    model = MemorialVideo
    extra = 0


@admin.register(Memorial)
class MemorialAdmin(admin.ModelAdmin):
    list_display = ("full_name", "owner", "status", "updated_at")
    list_filter = ("status", "created_at")
    search_fields = ("full_name", "subtitle", "owner__username")
    prepopulated_fields = {"slug": ("full_name",)}
    inlines = [MemoryInline, PhotoInline, VideoInline]


@admin.register(MemoryItem)
class MemoryItemAdmin(admin.ModelAdmin):
    list_display = ("title", "memorial", "category", "memory_date", "created_at")
    list_filter = ("category", "created_at")
    search_fields = ("title", "description", "memorial__full_name")


@admin.register(MemorialPhoto)
class MemorialPhotoAdmin(admin.ModelAdmin):
    list_display = ("memorial", "caption", "created_at")
    search_fields = ("memorial__full_name", "caption")


@admin.register(MemorialVideo)
class MemorialVideoAdmin(admin.ModelAdmin):
    list_display = ("memorial", "caption", "created_at")
    search_fields = ("memorial__full_name", "caption", "video_url")


@admin.register(CondolenceMessage)
class CondolenceMessageAdmin(admin.ModelAdmin):
    list_display = ("visitor_name", "memorial", "is_approved", "created_at")
    list_filter = ("is_approved", "created_at")
    search_fields = ("visitor_name", "message", "memorial__full_name")

# Register your models here.
