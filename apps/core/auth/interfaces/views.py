# apps/core/auth/interfaces/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from apps.core.auth.application.use_cases import AuthenticateUser
from apps.core.auth.infrastructure.repositories import UserRepository
from apps.core.security.jwt_service import JWTService

class LoginView(APIView):
    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        try:
            use_case = AuthenticateUser(UserRepository(), JWTService())
            result = use_case.execute(username, password)

            return Response({
                "status": "success",
                "token": result["token"],
                "user": {
                    "id": result["user"].id,
                    "username": result["user"].username,
                    "email": result["user"].email,
                    "role": result["user"].role.value,
                    "tenant_id": result["user"].tenant_id
                }
            }, status=status.HTTP_200_OK)

        except ValueError as e:
            return Response({
                "status": "error",
                "message": str(e)
            }, status=status.HTTP_401_UNAUTHORIZED)
