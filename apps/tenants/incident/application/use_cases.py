# apps/tenants/incident/application/use_cases.py
class ReportIncident:
    def __init__(self, incident_repo, event_bus):
        self.incident_repo = incident_repo
        self.event_bus = event_bus

    def execute(self, description, severity, reported_by):
        incident = self.incident_repo.create(description, severity, reported_by)
        self.event_bus.publish_incident_created(incident, incident.tenant_id)
        return incident
