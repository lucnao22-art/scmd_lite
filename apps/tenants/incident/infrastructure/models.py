# apps/tenants/incident/infrastructure/models.py
from django.db import models

class IncidentModel(models.Model):
    description = models.TextField()
    severity = models.CharField(max_length=20)
    reported_by = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def to_entity(self):
        from apps.tenants.incident.domain.entities import Incident
        return Incident(
            id=self.id,
            description=self.description,
            severity=self.severity,
            created_at=self.created_at,
            reported_by=self.reported_by
        )
