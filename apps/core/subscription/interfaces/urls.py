# apps/core/subscription/interfaces/urls.py
from django.urls import path
from apps.core.subscription.interfaces.views import SubscriptionUpgradeView, SubscriptionStatusView

urlpatterns = [
    path("upgrade/", SubscriptionUpgradeView.as_view(), name="subscription_upgrade"),
    path("status/", SubscriptionStatusView.as_view(), name="subscription_status"),
]
