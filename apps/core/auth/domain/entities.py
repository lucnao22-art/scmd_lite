# apps/core/auth/domain/entities.py
from enum import Enum
from dataclasses import dataclass

class Role(Enum):
    SUPERADMIN = "superadmin"
    TENANT_ADMIN = "tenant_admin"
    USER = "user"   # Operator/Staff

@dataclass
class UserEntity:
    id: str
    username: str
    email: str
    is_active: bool
    role: Role
    tenant_id: str | None = None
