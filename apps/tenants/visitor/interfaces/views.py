# apps/tenants/visitor/interfaces/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from apps.tenants.visitor.application.use_cases import RegisterVisitor, CheckoutVisitor
from apps.tenants.visitor.infrastructure.repositories import VisitorRepository

class VisitorRegisterView(APIView):
    def post(self, request):
        name = request.data.get("name")
        purpose = request.data.get("purpose")
        check_in = request.data.get("check_in")

        use_case = RegisterVisitor(VisitorRepository())
        visitor = use_case.execute(name, purpose, check_in)

        return Response({"status": "success", "visitor_id": visitor.id})

class VisitorCheckoutView(APIView):
    def post(self, request):
        visitor_id = request.data.get("visitor_id")
        check_out = request.data.get("check_out")

        use_case = CheckoutVisitor(VisitorRepository())
        visitor = use_case.execute(visitor_id, check_out)

        return Response({"status": "success", "visitor_id": visitor.id, "checked_out": True})
