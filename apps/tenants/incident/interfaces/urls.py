# apps/tenants/incident/interfaces/urls.py
from django.urls import path
from apps.tenants.incident.interfaces.views import IncidentReportView

urlpatterns = [
    path("report/", IncidentReportView.as_view(), name="incident_report"),
]
