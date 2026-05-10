from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from django.contrib.auth.models import User
from django.contrib.auth import authenticate

from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

from .models import (
    HealthRecord,
    Appointment,
    Medication
)

# =========================
# REGISTER
# =========================

class RegisterView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        print("REGISTER REQUEST:", request.data)

        username = str(
            request.data.get("username", "")
        ).strip()

        email = str(
            request.data.get("email", "")
        ).strip()

        password = str(
            request.data.get("password", "")
        ).strip()

        # =========================
        # VALIDATION
        # =========================

        if username == "" or password == "":

            return Response(
                {
                    "error":
                    "Username and password required"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # =========================
        # USER EXISTS
        # =========================

        if User.objects.filter(
            username=username
        ).exists():

            return Response(
                {
                    "error":
                    "Username already exists"
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # =========================
        # CREATE USER
        # =========================

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # =========================
        # CREATE TOKEN
        # =========================

        token = Token.objects.create(
            user=user
        )

        return Response({
            "message": "Signup successful",
            "token": token.key,
            "username": user.username
        })

# =========================
# LOGIN
# =========================

class LoginView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:

            return Response(
                {"error": "Invalid credentials"},
                status=401
            )

        token, created = Token.objects.get_or_create(
            user=user
        )

        return Response({
            "token": token.key,
            "username": user.username
        })


# =========================
# DASHBOARD
# =========================

class DashboardView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        return Response({
            "message": "Welcome to dashboard",
            "username": request.user.username
        })


# =========================
# HEALTH PROFILE
# =========================

class HealthProfileView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        return Response({
            "username": request.user.username
        })


# =========================
# FACE SCAN
# =========================

class FaceScanView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):

        return Response({
            "message": "Face scan successful",
            "status": "healthy"
        })


# =========================
# HEALTH RECORDS
# =========================

class HealthRecordListCreateView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        records = HealthRecord.objects.filter(
            user=request.user
        ).order_by("-created_at")

        data = []

        for record in records:

            data.append({
                "id": record.id,
                "patient_name": record.patient_name,
                "age": record.age,
                "diagnosis": record.diagnosis,
                "blood_pressure": record.blood_pressure,
                "heart_rate": record.heart_rate,
                "blood_sugar": record.blood_sugar,
                "temperature": record.temperature,
                "notes": record.notes,
                "created_at": record.created_at,
            })

        return Response(data)

    def post(self, request):

        record = HealthRecord.objects.create(
            user=request.user,
            patient_name=request.user.username,
            age=request.data.get("age", 0),
            diagnosis=request.data.get(
                "notes",
                "No diagnosis"
            ),
            blood_pressure=request.data.get(
                "blood_pressure",
                ""
            ),
            heart_rate=request.data.get(
                "heart_rate",
                ""
            ),
            blood_sugar=request.data.get(
                "blood_sugar",
                ""
            ),
            temperature=request.data.get(
                "temperature",
                ""
            ),
            notes=request.data.get(
                "notes",
                ""
            ),
        )

        return Response({
            "message": "Record created",
            "id": record.id
        })


class HealthRecordDetailView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):

        try:

            record = HealthRecord.objects.get(
                id=pk,
                user=request.user
            )

            record.blood_pressure = request.data.get(
                "blood_pressure",
                record.blood_pressure
            )

            record.heart_rate = request.data.get(
                "heart_rate",
                record.heart_rate
            )

            record.blood_sugar = request.data.get(
                "blood_sugar",
                record.blood_sugar
            )

            record.temperature = request.data.get(
                "temperature",
                record.temperature
            )

            record.notes = request.data.get(
                "notes",
                record.notes
            )

            record.save()

            return Response({
                "message": "Record updated"
            })

        except HealthRecord.DoesNotExist:

            return Response(
                {"error": "Record not found"},
                status=404
            )

    def delete(self, request, pk):

        try:

            record = HealthRecord.objects.get(
                id=pk,
                user=request.user
            )

            record.delete()

            return Response({
                "message": "Record deleted"
            })

        except HealthRecord.DoesNotExist:

            return Response(
                {"error": "Record not found"},
                status=404
            )


# =========================
# APPOINTMENTS CRUD
# =========================

class AppointmentView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        appointments = Appointment.objects.filter(
            user=request.user
        ).order_by("-id")

        data = []

        for item in appointments:

            data.append({
                "id": item.id,
                "title": item.title,
                "doctor": item.doctor,
                "date": item.date,
                "time": item.time,
                "notes": item.notes,
            })

        return Response(data)

    def post(self, request):

        appointment = Appointment.objects.create(
            user=request.user,
            title=request.data.get("title"),
            doctor=request.data.get("doctor"),
            date=request.data.get("date"),
            time=request.data.get("time"),
            notes=request.data.get("notes"),
        )

        return Response({
            "message": "Appointment created",
            "id": appointment.id
        })

    def put(self, request):

        try:

            appointment_id = request.data.get("id")

            appointment = Appointment.objects.get(
                id=appointment_id,
                user=request.user
            )

            appointment.title = request.data.get(
                "title",
                appointment.title
            )

            appointment.doctor = request.data.get(
                "doctor",
                appointment.doctor
            )

            appointment.date = request.data.get(
                "date",
                appointment.date
            )

            appointment.time = request.data.get(
                "time",
                appointment.time
            )

            appointment.notes = request.data.get(
                "notes",
                appointment.notes
            )

            appointment.save()

            return Response({
                "message": "Appointment updated"
            })

        except Appointment.DoesNotExist:

            return Response(
                {"error": "Appointment not found"},
                status=404
            )

    def delete(self, request):

        try:

            appointment_id = request.data.get("id")

            appointment = Appointment.objects.get(
                id=appointment_id,
                user=request.user
            )

            appointment.delete()

            return Response({
                "message": "Appointment deleted"
            })

        except Appointment.DoesNotExist:

            return Response(
                {"error": "Appointment not found"},
                status=404
            )


# =========================
# MEDICATION CRUD
# =========================

class MedicationView(APIView):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):

        medications = Medication.objects.filter(
            user=request.user
        ).order_by("-id")

        data = []

        for item in medications:

            data.append({
                "id": item.id,
                "name": item.name,
                "dosage": item.dosage,
                "frequency": item.frequency,
                "notes": item.notes,
            })

        return Response(data)

    def post(self, request):

        medication = Medication.objects.create(
            user=request.user,
            name=request.data.get("name"),
            dosage=request.data.get("dosage"),
            frequency=request.data.get("frequency"),
            notes=request.data.get("notes"),
        )

        return Response({
            "message": "Medication created",
            "id": medication.id
        })

    def put(self, request):

        try:

            medication_id = request.data.get("id")

            medication = Medication.objects.get(
                id=medication_id,
                user=request.user
            )

            medication.name = request.data.get(
                "name",
                medication.name
            )

            medication.dosage = request.data.get(
                "dosage",
                medication.dosage
            )

            medication.frequency = request.data.get(
                "frequency",
                medication.frequency
            )

            medication.notes = request.data.get(
                "notes",
                medication.notes
            )

            medication.save()

            return Response({
                "message": "Medication updated"
            })

        except Medication.DoesNotExist:

            return Response(
                {"error": "Medication not found"},
                status=404
            )

    def delete(self, request):

        try:

            medication_id = request.data.get("id")

            medication = Medication.objects.get(
                id=medication_id,
                user=request.user
            )

            medication.delete()

            return Response({
                "message": "Medication deleted"
            })

        except Medication.DoesNotExist:

            return Response(
                {"error": "Medication not found"},
                status=404
            )