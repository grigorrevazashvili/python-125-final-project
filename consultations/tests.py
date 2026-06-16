from datetime import date

from django.test import TestCase
from django.urls import reverse

from .models import Person, ThinkingType

from .services.calculations import (
    calculate_first_number,
    calculate_second_number,
    calculate_third_number,
    calculate_fourth_number,
)


class PersonResultViewTest(TestCase):

    def test_person_result_page(self):
        ThinkingType.objects.create(
            number_of_thinking_type=6,
            name_of_thinking_type="Rebel, Destroyer, and Dreamer",
            essence="Transformation and independence",
            description="A thinking type focused on freedom and inner change.",
        )

        person = Person.objects.create(
            first_name="Grigor",
            last_name="Revazashvili",
            date_of_birth=date(1995, 2, 11),
            place_of_birth="Moscow",
            city_of_residence="Tbilisi",
        )

        response = self.client.get(
            reverse("person_detail", kwargs={"pk": person.pk})
        )

        self.assertEqual(response.status_code, 200)

    def test_home_page_status_code(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_person_list_page_status_code(self):
        response = self.client.get(reverse("person_list"))
        self.assertEqual(response.status_code, 200)

    def test_person_creation(self):
        person = Person.objects.create(
            first_name="Grigor",
            last_name="Revazashvili",
            date_of_birth=date(1995, 2, 11),
            place_of_birth="Moscow",
            city_of_residence="Tbilisi",
        )

        self.assertEqual(person.first_name, "Grigor")
        self.assertEqual(person.last_name, "Revazashvili")

    def test_calculated_numbers(self):
        date_of_birth = "1995-02-11"

        first_number = calculate_first_number(date_of_birth)
        second_number = calculate_second_number(first_number)
        third_number = calculate_third_number(
            first_number,
            date_of_birth
        )
        fourth_number = calculate_fourth_number(third_number)

        self.assertEqual(first_number, 28)
        self.assertEqual(second_number, 10)
        self.assertEqual(third_number, 26)
        self.assertEqual(fourth_number, 8)
