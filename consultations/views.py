from django.urls import reverse_lazy
from .services.calculations import (
    calculate_first_number,
    calculate_second_number,
    calculate_third_number,
    calculate_fourth_number,
)
from .services.psychomatrix import build_pyschomatrix
from .services.thinking_type import determine_thinking_type
from .services.recommendations import get_recommendation_titles

from django.views.generic import (
    TemplateView,
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
)

from .models import (
    Person,
    Consultation,
    ThinkingType,
)

from .forms import (
    PersonForm,
    ConsultationForm,
)


class HomePageView(TemplateView):
    template_name = "consultations/home.html"

    extra_context = {
        "title": "Numerological Consultant",
        "subtitle": "Discover Your Numerological Profile",
    }


class PersonListView(ListView):
    model = Person
    template_name = "consultations/person_list.html"
    context_object_name = "persons"


class PersonDetailView(DetailView):
    model = Person
    template_name = "consultations/person_detail.html"
    context_object_name = "person"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        date_of_birth = str(self.object.date_of_birth)

        first_number = calculate_first_number(date_of_birth)
        second_number = calculate_second_number(first_number)
        third_number = calculate_third_number(first_number, date_of_birth)
        fourth_number = calculate_fourth_number(third_number)

        psychomatrix = build_pyschomatrix(date_of_birth)

        context["calculated_numbers"] = {
            "first": first_number,
            "second": second_number,
            "third": third_number,
            "fourth": fourth_number,
        }

        context["psychomatrix"] = psychomatrix

        context["matrix_display"] = {
            1: "1" * psychomatrix[1],
            2: "2" * psychomatrix[2],
            3: "3" * psychomatrix[3],
            4: "4" * psychomatrix[4],
            5: "5" * psychomatrix[5],
            6: "6" * psychomatrix[6],
            7: "7" * psychomatrix[7],
            8: "8" * psychomatrix[8],
            9: "9" * psychomatrix[9],
        }

        thinking_type_number = determine_thinking_type(date_of_birth)

        context["thinking_type"] = ThinkingType.objects.get(
            number_of_thinking_type=thinking_type_number
        )
        context["recommendations"] = get_recommendation_titles(date_of_birth)

        context["consultations"] = Consultation.objects.filter(
            person=self.object)

        return context


class PersonCreateView(CreateView):
    model = Person
    form_class = PersonForm
    template_name = "consultations/person_form.html"

    def get_success_url(self):
        return reverse_lazy("person_detail", kwargs={"pk": self.object.pk})


class PersonUpdateView(UpdateView):
    model = Person
    form_class = PersonForm
    template_name = "consultations/person_form.html"
    success_url = reverse_lazy("person_list")


class PersonDeleteView(DeleteView):
    model = Person
    template_name = "consultations/person_confirm_delete.html"
    success_url = reverse_lazy("person_list")


class ConsultationCreateView(CreateView):
    model = Consultation
    form_class = ConsultationForm
    template_name = "consultations/consultation_form.html"
    success_url = reverse_lazy("person_list")
