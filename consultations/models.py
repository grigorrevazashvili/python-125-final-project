from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError


def validate_person_name(value):
    if len(value.strip()) < 2:
        raise ValidationError(
            "Name must contain at least 2 characters."
        )


class Person(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    place_of_birth = models.CharField(max_length=100)
    city_of_residence = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse(
            'person detail',
            kwargs={'pk': self.pk}
        )


class Consultation(models.Model):
    person = models.ForeignKey(Person, on_delete=models.CASCADE)
    calculated_numbers = models.CharField(max_length=255)
    psychomatrix = models.TextField()
    thinking_type = models.ForeignKey(
        'ThinkingType',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    recommendations = models.ManyToManyField(
        'Recommendation',
        blank=True
    )
    attached_file = models.FileField(
        upload_to='consultation_files/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Consultation for {self.person}"


class ThinkingType(models.Model):
    number_of_thinking_type = models.PositiveSmallIntegerField(
        unique=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(6)
        ]
    )
    name_of_thinking_type = models.CharField(max_length=150)
    essence = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return (
            f"{self.number_of_thinking_type} - "
            f"{self.name_of_thinking_type}"
        )


class Recommendation(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()

    def __str__(self):
        return self.title


class MatrixNumberMeaning(models.Model):
    number = models.PositiveSmallIntegerField(
        unique=True,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(9)
        ]
    )
    meaning = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.number} - {self.meaning}"
