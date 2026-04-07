# apps/core/auth/infrastructure/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models
from apps.core.auth.domain.entities import Role, UserEntity

class UserModel(AbstractUser):
    role = models.CharField(
        max_length=20,
        choices=[(role.value, role.name) for role in Role],
        default=Role.USER.value
    )
    tenant_id = models.CharField(max_length=50, null=True, blank=True)

    def to_entity(self):
        return UserEntity(
            id=self.id,
            username=self.username,
            email=self.email,
            is_active=self.is_active,
            role=Role(self.role),
            tenant_id=self.tenant_id
        )
