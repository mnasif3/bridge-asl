from django.shortcuts import render, redirect, get_object_or_404
from .models import VocabularyEntry
from .forms import VocabularyEntryForm


def home(request):
    return render(request, "communication/home.html")


def vocabulary_list(request):
    entries = VocabularyEntry.objects.all()

    return render(
        request,
        "communication/vocabulary.html",
        {"entries": entries}
    )


def vocabulary_add(request):
    if request.method == "POST":
        form = VocabularyEntryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("vocabulary")
    else:
        form = VocabularyEntryForm()

    return render(
        request,
        "communication/vocabulary_form.html",
        {"form": form, "page_title": "Add Vocabulary"}
    )


def vocabulary_edit(request, entry_id):
    entry = get_object_or_404(VocabularyEntry, id=entry_id)

    if request.method == "POST":
        form = VocabularyEntryForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect("vocabulary")
    else:
        form = VocabularyEntryForm(instance=entry)

    return render(
        request,
        "communication/vocabulary_form.html",
        {"form": form, "page_title": "Edit Vocabulary"}
    )


def vocabulary_delete(request, entry_id):
    entry = get_object_or_404(VocabularyEntry, id=entry_id)

    if request.method == "POST":
        entry.delete()
        return redirect("vocabulary")

    return render(
        request,
        "communication/vocabulary_confirm_delete.html",
        {"entry": entry}
    )
