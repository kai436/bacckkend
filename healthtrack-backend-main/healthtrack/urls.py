from django.contrib import admin
from django.urls import path

from api.views import (
    RegisterView,
    LoginView,
    DashboardView,
    HealthProfileView,
    FaceScanView,
    HealthRecordListCreateView,
    HealthRecordDetailView,
    AppointmentView,
    MedicationView,
)

urlpatterns = [

    path('admin/', admin.site.urls),

    path('api/register/', RegisterView.as_view()),
    path('api/login/', LoginView.as_view()),

    path('api/dashboard/', DashboardView.as_view()),
    path('api/health-profile/', HealthProfileView.as_view()),
    path('api/face-scan/', FaceScanView.as_view()),

    path('api/records/', HealthRecordListCreateView.as_view()),
    path('api/records/<int:pk>/', HealthRecordDetailView.as_view()),

    path('api/appointments/', AppointmentView.as_view()),
    path('api/medications/', MedicationView.as_view()),
]