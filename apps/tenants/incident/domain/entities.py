# apps/tenants/incident/domain/entities.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Incident:
    id: str
    description: str
    severity: str
    created_at: datetime
    reported_by: str

    def is_critical(self) -> bool:
        return self.severity.lower() in ["high", "critical"]
