# apps/core/auth/middleware.py
from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
from apps.core.security.jwt_service import JWTService
from apps.core.auth.domain.entities import Role, UserEntity

class JWTAuthenticationMiddleware(MiddlewareMixin):
    def process_request(self, request):
        auth_header = request.META.get("HTTP_AUTHORIZATION", "")
        if not auth_header.startswith("Bearer "):
            request.user = None
            return

        token = auth_header.split(" ")[1]
        jwt_service = JWTService()

        try:
            payload = jwt_service.decode_token(token)

            # Gắn thông tin user vào request
            request.user = UserEntity(
                id=payload.get("user_id"),
                username=payload.get("username"),
                email=payload.get("email", ""),
                is_active=True,
                role=Role(payload.get("role")),
                tenant_id=payload.get("tenant_id")
            )

        except ValueError as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=401)
