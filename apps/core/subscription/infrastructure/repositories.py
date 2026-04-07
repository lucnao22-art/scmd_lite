# apps/core/subscription/infrastructure/repositories.py
from apps.core.subscription.infrastructure.models import SubscriptionModel
from datetime import timedelta, datetime

class SubscriptionRepository:
    def create(self, tenant_id, plan, duration_days):
        end_date = datetime.now() + timedelta(days=duration_days)
        sub = SubscriptionModel.objects.create(
            tenant_id=tenant_id,
            plan=plan,
            end_date=end_date
        )
        return sub.to_entity()

    def cancel(self, subscription_id):
        sub = SubscriptionModel.objects.get(id=subscription_id)
        sub.status = "cancelled"
        sub.save()
        return sub.to_entity()
