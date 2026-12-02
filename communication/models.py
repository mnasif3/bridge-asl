from django.db import models


class VocabularyEntry(models.Model):

    CATEGORY_CHOICES = [
        ("everyday", "Everyday"),
        ("work", "Work"),
        ("names", "Names"),
        ("places", "Places"),
        ("other", "Other"),
    ]

    ENTRY_TYPE_CHOICES = [
        ("personal", "Personal / User-added"),
        ("reviewed", "Reviewed with an ASL collaborator"),
    ]

    term = models.CharField(max_length=150)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="everyday"
    )

    entry_type = models.CharField(
        max_length=20,
        choices=ENTRY_TYPE_CHOICES,
        default="personal"
    )

    description = models.TextField(
        help_text="Describe the sign, meaning, or agreed-upon expression."
    )

    demonstration_url = models.URLField(
        blank=True,
        help_text="Optional link to an ASL demonstration video."
    )

    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.term

    class Meta:
        ordering = ["term"]
