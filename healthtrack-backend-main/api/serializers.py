# api/serializers.py

from rest_framework import serializers

from .models import (
    HealthRecord,
    Appointment,
    Medication,
)





class HealthRecordSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = HealthRecord

        fields = "__all__"





class AppointmentSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Appointment

        fields = "__all__"





class MedicationSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Medication

        fields = "__all__"