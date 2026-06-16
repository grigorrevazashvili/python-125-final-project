from django.urls import path

from .views import (
    HomePageView,
    PersonListView,
    PersonDetailView,
    PersonCreateView,
    PersonUpdateView,
    PersonDeleteView,
    ConsultationCreateView,
)

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
    path("persons/", PersonListView.as_view(), name="person_list"),
    path("persons/<int:pk>/", PersonDetailView.as_view(), name="person_detail"),
    path("persons/create/", PersonCreateView.as_view(), name="person_create"),
    path("persons/<int:pk>/update/",
         PersonUpdateView.as_view(), name="person_update"),
    path("persons/<int:pk>/delete/",
         PersonDeleteView.as_view(), name="person_delete"),
    path("consultations/create/", ConsultationCreateView.as_view(),
         name="consultation_create"),
]
