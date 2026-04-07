# apps/tenants/patrol/infrastructure/repositories.py
from apps.tenants.patrol.domain.entities import PatrolPoint
from django.utils import timezone

class PatrolRepository:
    def save(self, patrol_point: PatrolPoint, guard_id: str, timestamp):
        # ORM mapping
        from apps.tenants.patrol.infrastructure.models import PatrolLog
        log = PatrolLog.objects.create(
            patrol_point_id=patrol_point.id,
            guard_id=guard_id,
            timestamp=timestamp or timezone.now()
        )
        return log
