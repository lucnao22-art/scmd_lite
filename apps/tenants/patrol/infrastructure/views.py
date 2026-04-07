# apps/tenants/patrol/interfaces/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from apps.tenants.patrol.application.use_cases import ConfirmPatrolPoint
from apps.tenants.patrol.infrastructure.repositories import PatrolRepository

class PatrolConfirmView(APIView):
    def post(self, request):
        patrol_point_id = request.data.get("patrol_point_id")
        guard_id = request.data.get("guard_id")
        timestamp = request.data.get("timestamp")

        # Load entity
        from apps.tenants.patrol.infrastructure.models import PatrolPointModel
        patrol_point_model = PatrolPointModel.objects.get(id=patrol_point_id)
        patrol_point = patrol_point_model.to_entity()

        use_case = ConfirmPatrolPoint(PatrolRepository())
        result = use_case.execute(patrol_point, timestamp, guard_id)

        return Response({"status": "success", "log_id": result.id})
