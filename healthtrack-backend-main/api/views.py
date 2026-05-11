from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .models import HealthRecord, Appointment, Medication

# ===== AUTH =====
class RegisterView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get("username", "").strip()
        password = request.data.get("password", "").strip()
        email = request.data.get("email", "").strip()

        if not username or not password:
            return Response({"error": "Username and password required"}, status=400)
        if User.objects.filter(username=username).exists():
            return Response({"error": "Username already exists"}, status=400)

        user = User.objects.create_user(username=username, password=password, email=email)
        token = Token.objects.create(user=user)
        return Response({"message": "Signup successful", "token": token.key, "username": user.username})


class LoginView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        user = authenticate(username=username, password=password)
        if not user:
            return Response({"error": "Invalid credentials"}, status=401)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "username": user.username})


# ===== DASHBOARD =====
class DashboardView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records_count = HealthRecord.objects.filter(user=request.user).count()
        appointments_count = Appointment.objects.filter(user=request.user).count()
        meds_count = Medication.objects.filter(user=request.user).count()
        return Response({
            "username": request.user.username,
            "total_records": records_count,
            "total_appointments": appointments_count,
            "total_meds": meds_count
        })


# ===== HEALTH RECORDS =====
class HealthRecordListCreateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        records = HealthRecord.objects.filter(user=request.user).order_by("-created_at")
        data = [
            {
                "id": r.id,
                "patient_name": r.patient_name,
                "age": r.age,
                "blood_pressure": r.blood_pressure,
                "heart_rate": r.heart_rate,
                "blood_sugar": r.blood_sugar,
                "temperature": r.temperature,
                "notes": r.notes
            } for r in records
        ]
        return Response(data)

    def post(self, request):
        record = HealthRecord.objects.create(
            user=request.user,
            patient_name=request.user.username,
            age=request.data.get("age", 0),
            blood_pressure=request.data.get("blood_pressure", ""),
            heart_rate=request.data.get("heart_rate", ""),
            blood_sugar=request.data.get("blood_sugar", ""),
            temperature=request.data.get("temperature", ""),
            notes=request.data.get("notes", "")
        )
        return Response({"message": "Record created", "id": record.id})


class HealthRecordDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        record = HealthRecord.objects.get(id=pk, user=request.user)
        record.age = request.data.get("age", record.age)
        record.blood_pressure = request.data.get("blood_pressure", record.blood_pressure)
        record.heart_rate = request.data.get("heart_rate", record.heart_rate)
        record.blood_sugar = request.data.get("blood_sugar", record.blood_sugar)
        record.temperature = request.data.get("temperature", record.temperature)
        record.notes = request.data.get("notes", record.notes)
        record.save()
        return Response({"message": "Record updated"})

    def delete(self, request, pk):
        record = HealthRecord.objects.get(id=pk, user=request.user)
        record.delete()
        return Response({"message": "Record deleted"})


# ===== APPOINTMENTS =====
class AppointmentListCreateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        appointments = Appointment.objects.filter(user=request.user).order_by("-id")
        data = [{"id": a.id, "title": a.title, "doctor": a.doctor, "date": a.date, "time": a.time, "notes": a.notes} for a in appointments]
        return Response(data)

    def post(self, request):
        appointment = Appointment.objects.create(
            user=request.user,
            title=request.data.get("title"),
            doctor=request.data.get("doctor"),
            date=request.data.get("date"),
            time=request.data.get("time"),
            notes=request.data.get("notes")
        )
        return Response({"message": "Appointment created", "id": appointment.id})


class AppointmentDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        appointment = Appointment.objects.get(id=pk, user=request.user)
        appointment.title = request.data.get("title", appointment.title)
        appointment.doctor = request.data.get("doctor", appointment.doctor)
        appointment.date = request.data.get("date", appointment.date)
        appointment.time = request.data.get("time", appointment.time)
        appointment.notes = request.data.get("notes", appointment.notes)
        appointment.save()
        return Response({"message": "Appointment updated"})

    def delete(self, request, pk):
        appointment = Appointment.objects.get(id=pk, user=request.user)
        appointment.delete()
        return Response({"message": "Appointment deleted"})


# ===== MEDICATIONS =====
class MedicationListCreateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        meds = Medication.objects.filter(user=request.user).order_by("-id")
        data = [{"id": m.id, "name": m.name, "dosage": m.dosage, "frequency": m.frequency, "notes": m.notes} for m in meds]
        return Response(data)

    def post(self, request):
        med = Medication.objects.create(
            user=request.user,
            name=request.data.get("name"),
            dosage=request.data.get("dosage"),
            frequency=request.data.get("frequency"),
            notes=request.data.get("notes")
        )
        return Response({"message": "Medication created", "id": med.id})


class MedicationDetailView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def put(self, request, pk):
        med = Medication.objects.get(id=pk, user=request.user)
        med.name = request.data.get("name", med.name)
        med.dosage = request.data.get("dosage", med.dosage)
        med.frequency = request.data.get("frequency", med.frequency)
        med.notes = request.data.get("notes", med.notes)
        med.save()
        return Response({"message": "Medication updated"})

    def delete(self, request, pk):
        med = Medication.objects.get(id=pk, user=request.user)
        med.delete()
        return Response({"message": "Medication deleted"})