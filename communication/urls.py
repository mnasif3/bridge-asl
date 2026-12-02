from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("vocabulary/", views.vocabulary_list, name="vocabulary"),

    path("vocabulary/add/", views.vocabulary_add, name="vocabulary_add"),

    path(
        "vocabulary/<int:entry_id>/edit/",
        views.vocabulary_edit,
        name="vocabulary_edit"
    ),

    path(
        "vocabulary/<int:entry_id>/delete/",
        views.vocabulary_delete,
        name="vocabulary_delete"
    ),
]
