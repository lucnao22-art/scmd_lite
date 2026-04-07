# apps/tenants/incident/infrastructure/repositories.py
from apps.tenants.incident.infrastructure.models import IncidentModel

class IncidentRepository:
    def create(self, description, severity, reported_by):
        incident = IncidentModel.objects.create(
            description=description,
            severity=severity,
            reported_by=reported_by
        )
        return incident.to_entity()
