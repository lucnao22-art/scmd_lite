# apps/tenants/visitor/domain/entities.py
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Visitor:
    id: str
    name: str
    purpose: str
    check_in: datetime
    check_out: datetime | None
