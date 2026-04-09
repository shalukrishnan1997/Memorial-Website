from django.conf import settings
from django.db import models
from django.template.defaultfilters import slugify
from django.urls import reverse


class Memorial(models.Model):
    STATUS_DRAFT = "draft"
    STATUS_PUBLISHED = "published"
    STATUS_CHOICES = [
        (STATUS_DRAFT, "Draft"),
        (STATUS_PUBLISHED, "Published"),
    ]

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="memorials"
    )
    full_name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, max_length=220, blank=True)
    cover_image = models.ImageField(upload_to="memorial/covers/", blank=True, null=True)
    profile_image = models.ImageField(upload_to="memorial/profiles/", blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    date_of_death = models.DateField(blank=True, null=True)
    subtitle = models.CharField(max_length=255, blank=True)
    biography = models.TextField(blank=True)
    tribute_quote = models.CharField(max_length=255, blank=True)
    family_details = models.TextField(blank=True)
    event_details = models.TextField(blank=True)
    memorial_location = models.CharField(max_length=255, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_DRAFT)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self):
        return self.full_name

    def get_absolute_url(self):
        return reverse("memorial_public_detail", kwargs={"slug": self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.full_name) or "memorial"
            slug = base_slug
            counter = 1
            while Memorial.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                counter += 1
                slug = f"{base_slug}-{counter}"
            self.slug = slug
        super().save(*args, **kwargs)


class MemoryItem(models.Model):
    CATEGORY_CHOICES = [
        ("childhood", "Childhood"),
        ("family", "Family"),
        ("achievements", "Achievements"),
        ("special", "Special Moments"),
        ("other", "Other"),
    ]

    memorial = models.ForeignKey(
        Memorial, on_delete=models.CASCADE, related_name="memories"
    )
    title = models.CharField(max_length=150)
    description = models.TextField()
    memory_date = models.DateField(blank=True, null=True)
    photo = models.ImageField(upload_to="memorial/memories/photos/", blank=True, null=True)
    video = models.FileField(upload_to="memorial/memories/videos/", blank=True, null=True)
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default="other")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-memory_date", "-created_at"]

    def __str__(self):
        return f"{self.memorial.full_name} - {self.title}"


class MemorialPhoto(models.Model):
    memorial = models.ForeignKey(Memorial, on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField(upload_to="memorial/gallery/photos/")
    caption = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Photo: {self.memorial.full_name}"


class MemorialVideo(models.Model):
    memorial = models.ForeignKey(Memorial, on_delete=models.CASCADE, related_name="videos")
    video_file = models.FileField(upload_to="memorial/gallery/videos/", blank=True, null=True)
    video_url = models.URLField(blank=True)
    caption = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Video: {self.memorial.full_name}"


class CondolenceMessage(models.Model):
    memorial = models.ForeignKey(
        Memorial, on_delete=models.CASCADE, related_name="condolences"
    )
    visitor_name = models.CharField(max_length=120)
    message = models.TextField(max_length=1000)
    is_approved = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.visitor_name} -> {self.memorial.full_name}"

# Create your models here.
