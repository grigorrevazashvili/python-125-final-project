from django import forms

from .models import (
    Person,
    Consultation,
)


class PersonForm(forms.ModelForm):
    date_of_birth = forms.DateField(
        widget=forms.DateInput(attrs={
            "type": "date",
            "class": "form-control",
        })
    )

    class Meta:
        model = Person
        fields = [
            "first_name",
            "last_name",
            "date_of_birth",
            "place_of_birth",
            "city_of_residence",
        ]

        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "place_of_birth": forms.TextInput(attrs={"class": "form-control"}),
            "city_of_residence": forms.TextInput(attrs={"class": "form-control"}),
        }


class ConsultationForm(forms.ModelForm):

    class Meta:
        model = Consultation
        fields = [
            "person",
            "calculated_numbers",
            "psychomatrix",
            "thinking_type",
            "recommendations",
            "attached_file",
        ]

        widgets = {
            "person": forms.Select(attrs={"class": "form-select"}),
            "calculated_numbers": forms.TextInput(attrs={"class": "form-control"}),
            "psychomatrix": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
            }),
            "thinking_type": forms.Select(attrs={"class": "form-select"}),
            "recommendations": forms.SelectMultiple(attrs={
                "class": "form-select",
                "size": 5,
            }),
            "attached_file": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }
