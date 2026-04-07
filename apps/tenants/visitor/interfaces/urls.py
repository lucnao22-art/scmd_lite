# apps/tenants/visitor/interfaces/urls.py
from django.urls import path
from apps.tenants.visitor.interfaces.views import VisitorCheckInView, VisitorCheckOutView

urlpatterns = [
    path("checkin/", VisitorCheckInView.as_view(), name="visitor_checkin"),
    path("checkout/", VisitorCheckOutView.as_view(), name="visitor_checkout"),
]
