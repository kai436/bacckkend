from django.db import models
from django.contrib.auth.models import User


class HealthRecord(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    # =========================
    # OLD REQUIRED FIELDS
    # =========================

    patient_name = models.CharField(
        max_length=100,
        default=""
    )

    age = models.IntegerField(
        default=0
    )

    diagnosis = models.TextField(
        default=""
    )

    # =========================
    # NEW HEALTH FIELDS
    # =========================

    blood_pressure = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    heart_rate = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    blood_sugar = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    temperature = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.patient_name


class Appointment(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    title = models.CharField(
        max_length=200
    )

    doctor = models.CharField(
        max_length=200
    )

    date = models.CharField(
        max_length=100
    )

    time = models.CharField(
        max_length=100
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.title


class Medication(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    name = models.CharField(
        max_length=200
    )

    dosage = models.CharField(
        max_length=100
    )

    frequency = models.CharField(
        max_length=100
    )

    notes = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.name