# apps/core/subscription/domain/entities.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Subscription:
    id: str
    tenant_id: str
    plan: str  # Free, Lite, Pro
    status: str  # active, expired, cancelled
    start_date: datetime
    end_date: datetime

    def is_active(self) -> bool:
        return self.status == "active" and self.end_date > datetime.now()
