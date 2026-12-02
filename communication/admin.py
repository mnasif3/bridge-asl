from django.contrib import admin
from .models import VocabularyEntry


@admin.register(VocabularyEntry)
class VocabularyEntryAdmin(admin.ModelAdmin):
    list_display = (
        "term",
        "category",
        "entry_type",
        "created_at",
    )

    list_filter = ("category", "entry_type")

    search_fields = ("term", "description", "notes")
