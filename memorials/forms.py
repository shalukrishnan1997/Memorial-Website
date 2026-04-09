from django import forms

from .models import CondolenceMessage, Memorial, MemorialPhoto, MemorialVideo, MemoryItem


class DateInput(forms.DateInput):
    input_type = "date"


class MemorialForm(forms.ModelForm):
    class Meta:
        model = Memorial
        fields = [
            "full_name",
            "cover_image",
            "profile_image",
            "date_of_birth",
            "date_of_death",
            "subtitle",
            "biography",
            "tribute_quote",
            "family_details",
            "event_details",
            "memorial_location",
            "status",
        ]
        widgets = {
            "date_of_birth": DateInput(),
            "date_of_death": DateInput(),
            "biography": forms.Textarea(attrs={"rows": 4}),
            "family_details": forms.Textarea(attrs={"rows": 3}),
            "event_details": forms.Textarea(attrs={"rows": 3}),
        }


class MemoryItemForm(forms.ModelForm):
    class Meta:
        model = MemoryItem
        fields = ["title", "description", "memory_date", "photo", "video", "category"]
        widgets = {"memory_date": DateInput(), "description": forms.Textarea(attrs={"rows": 3})}


class MemorialPhotoForm(forms.ModelForm):
    class Meta:
        model = MemorialPhoto
        fields = ["image", "caption"]


class MemorialVideoForm(forms.ModelForm):
    class Meta:
        model = MemorialVideo
        fields = ["video_file", "video_url", "caption"]


class CondolenceForm(forms.ModelForm):
    class Meta:
        model = CondolenceMessage
        fields = ["visitor_name", "message"]
        widgets = {"message": forms.Textarea(attrs={"rows": 3})}
