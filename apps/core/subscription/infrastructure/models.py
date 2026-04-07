# apps/core/subscription/infrastructure/models.py
from django.db import models

class SubscriptionModel(models.Model):
    tenant_id = models.CharField(max_length=50)
    plan = models.CharField(max_length=20)
    status = models.CharField(max_length=20, default="active")
    start_date = models.DateTimeField(auto_now_add=True)
    end_date = models.DateTimeField()

    def to_entity(self):
        from apps.core.subscription.domain.entities import Subscription
        return Subscription(
            id=self.id,
            tenant_id=self.tenant_id,
            plan=self.plan,
            status=self.status,
            start_date=self.start_date,
            end_date=self.end_date
        )
