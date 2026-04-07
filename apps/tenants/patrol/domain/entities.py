# apps/tenants/patrol/domain/entities.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class PatrolPoint:
    id: str
    location: str
    scheduled_time: datetime

    def is_valid_time(self, timestamp: datetime) -> bool:
        return abs((self.scheduled_time - timestamp).seconds) < 300
