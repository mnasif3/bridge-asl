from django import forms
from .models import VocabularyEntry


class VocabularyEntryForm(forms.ModelForm):

    class Meta:
        model = VocabularyEntry
        fields = [
            "term",
            "category",
            "entry_type",
            "description",
            "demonstration_url",
            "notes",
        ]

        widgets = {
            "term": forms.TextInput(attrs={
                "placeholder": "Example: Good morning"
            }),
            "description": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Describe the sign or agreed expression..."
            }),
            "demonstration_url": forms.URLInput(attrs={
                "placeholder": "https://example.com/video"
            }),
            "notes": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": "Additional notes (optional)"
            }),
        }
