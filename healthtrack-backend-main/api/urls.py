# healthtrack/urls.py
from django.contrib import admin
from django.urls import path, include
from api.views import (
    RegisterView, LoginView, DashboardView, HealthProfileView,
    HealthRecordListCreateView, HealthRecordDetailView,
    AppointmentListCreateView, AppointmentDetailView,
    MedicationListCreateView, MedicationDetailView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),

    # AUTH
    path('api/register/', RegisterView.as_view()),
    path('api/login/', LoginView.as_view()),

    # DASHBOARD
    path('api/dashboard/', DashboardView.as_view()),

    # HEALTH PROFILE
    path('api/health-profile/', HealthProfileView.as_view()),

    # RECORDS
    path('api/records/', HealthRecordListCreateView.as_view()),
    path('api/records/<int:pk>/', HealthRecordDetailView.as_view()),

    # APPOINTMENTS
    path('api/appointments/', AppointmentListCreateView.as_view()),
    path('api/appointments/<int:pk>/', AppointmentDetailView.as_view()),

    # MEDICATIONS
    path('api/medications/', MedicationListCreateView.as_view()),
    path('api/medications/<int:pk>/', MedicationDetailView.as_view()),
]