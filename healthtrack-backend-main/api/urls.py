from django.contrib import admin
from django.urls import path, include

from api.views import *

urlpatterns = [

    path('admin/', admin.site.urls),

    path(
        'api-auth/',
        include('rest_framework.urls')
    ),

    # AUTH
    path(
        'api/register/',
        RegisterView.as_view()
    ),

    path(
        'api/login/',
        LoginView.as_view()
    ),

    # DASHBOARD
    path(
        'api/dashboard/',
        DashboardView.as_view()
    ),

    # PROFILE
    path(
        'api/health-profile/',
        HealthProfileView.as_view()
    ),

    # RECORDS
    path(
        'api/records/',
        HealthRecordListCreateView.as_view()
    ),

    path(
        'api/records/<int:pk>/',
        HealthRecordDetailView.as_view()
    ),

    # APPOINTMENTS
    path(
        'api/appointments/',
        AppointmentListCreateView.as_view()
    ),

    # MEDICATIONS
    path(
        'api/medications/',
        MedicationListCreateView.as_view()
    ),

    # FACE SCAN
    path(
        'api/face-scan/',
        face_scan_view
    ),
]