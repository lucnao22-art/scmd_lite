# apps/core/subscription/interfaces/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from apps.core.subscription.application.use_cases import ActivateSubscription, CancelSubscription
from apps.core.subscription.infrastructure.repositories import SubscriptionRepository
from apps.core.event_bus import publish_event

class SubscriptionActivateView(APIView):
    def post(self, request):
        tenant_id = request.data.get("tenant_id")
        plan = request.data.get("plan")
        duration_days = int(request.data.get("duration_days", 30))

        use_case = ActivateSubscription(SubscriptionRepository(), event_bus=publish_event)
        subscription = use_case.execute(tenant_id, plan, duration_days)

        return Response({"status": "success", "subscription_id": subscription.id})

class SubscriptionCancelView(APIView):
    def post(self, request):
        subscription_id = request.data.get("subscription_id")

        use_case = CancelSubscription(SubscriptionRepository(), event_bus=publish_event)
        subscription = use_case.execute(subscription_id)

        return Response({"status": "success", "subscription_id": subscription.id, "status": subscription.status})
