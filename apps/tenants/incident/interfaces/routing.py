# apps/tenants/incident/interfaces/routing.py
from django.urls import path
from apps.tenants.incident.interfaces.consumers import IncidentConsumer

websocket_urlpatterns = [
    path("ws/incident/", IncidentConsumer.as_asgi()),
]
