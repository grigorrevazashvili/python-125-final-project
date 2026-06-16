from django.contrib import admin
from .models import (
    Person,
    Consultation,
    ThinkingType,
    Recommendation,
    MatrixNumberMeaning,
)


class ConsultationInline(admin.TabularInline):
    model = Consultation
    extra = 1


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "date_of_birth",
        "place_of_birth",
        "city_of_residence",
    )

    search_fields = (
        "first_name",
        "last_name",
        "place_of_birth",
        "city_of_residence"
    )

    list_filter = (
        "city_of_residence",
        "place_of_birth",
    )
    inlines = [
        ConsultationInline,
    ]


@admin.register(Consultation)
class ConsultationAdmin(admin.ModelAdmin):
    list_display = (
        "person",
        "calculated_numbers",
        "thinking_type",
        "created_at",
    )

    search_fields = (
        "person__first_name",
        "person__last_name",
        "calculated_numbers",
    )

    list_filter = (
        "thinking_type",
        "created_at",
    )


@admin.register(ThinkingType)
class ThinkingTypeAdmin(admin.ModelAdmin):
    list_display = (
        "number_of_thinking_type",
        "name_of_thinking_type",
    )

    search_fields = (
        "name_of_thinking_type",
    )

    list_filter = (
        "number_of_thinking_type",
    )


@admin.register(Recommendation)
class RecommendationAdmin (admin.ModelAdmin):
    list_display = (
        "title",
        "description",
    )

    search_fields = (
        "title",
        "description",
    )


@admin.register(MatrixNumberMeaning)
class MatrixNumberMeaningAdmin(admin.ModelAdmin):
    list_display = (
        "number",
        "meaning",
    )

    search_fields = (
        "meaning",
    )

    list_filter = (
        "number",
    )

# Register your models here.
