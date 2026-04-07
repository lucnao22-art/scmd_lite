# apps/core/subscription/application/use_cases.py
class ActivateSubscription:
    def __init__(self, subscription_repo, event_bus):
        self.subscription_repo = subscription_repo
        self.event_bus = event_bus

    def execute(self, tenant_id, plan, duration_days):
        subscription = self.subscription_repo.create(tenant_id, plan, duration_days)
        self.event_bus.publish_event("subscription.activated", {"tenant_id": tenant_id, "plan": plan})
        return subscription

class CancelSubscription:
    def __init__(self, subscription_repo, event_bus):
        self.subscription_repo = subscription_repo
        self.event_bus = event_bus

    def execute(self, subscription_id):
        subscription = self.subscription_repo.cancel(subscription_id)
        self.event_bus.publish_event("subscription.cancelled", {"subscription_id": subscription_id})
        return subscription
