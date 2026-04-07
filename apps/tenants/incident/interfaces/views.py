# apps/tenants/incident/interfaces/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.tenants.incident.application.use_cases import ReportIncident
from apps.tenants.incident.infrastructure.repositories import IncidentRepository
from apps.core.event_bus import publish_incident_created
from apps.core.auth.permissions import RolePermission
from apps.core.auth.domain.entities import Role

class IncidentReportView(APIView):
    # Chỉ cho phép User và TenantAdmin báo cáo sự cố
    permission_classes = [RolePermission.for_roles([Role.USER, Role.TENANT_ADMIN])]

    def post(self, request):
        description = request.data.get("description")
        severity = request.data.get("severity")

        # Người báo cáo lấy từ JWT (request.user) thay vì client gửi lên
        reported_by = request.user.id if request.user else None

        use_case = ReportIncident(IncidentRepository(), event_bus=publish_incident_created)
        try:
            incident = use_case.execute(description, severity, reported_by)
            return Response(
                {"status": "success", "incident_id": incident.id},
                status=status.HTTP_201_CREATED
            )
        except ValueError as e:
            return Response(
                {"status": "error", "message": str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
