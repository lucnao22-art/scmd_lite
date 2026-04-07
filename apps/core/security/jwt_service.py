# apps/core/security/jwt_service.py
import jwt
import datetime
from django.conf import settings

class JWTService:
    def __init__(self):
        self.secret_key = settings.SECRET_KEY
        self.algorithm = "HS256"
        self.access_token_exp_minutes = 30   # Thời gian sống của access token
        self.refresh_token_exp_days = 7      # Thời gian sống của refresh token

    def generate_token(self, payload: dict):
        """
        Sinh access token và refresh token từ payload.
        Payload phải chứa: user_id, username, role, tenant_id
        """
        now = datetime.datetime.utcnow()

        access_payload = {
            **payload,
            "type": "access",
            "exp": now + datetime.timedelta(minutes=self.access_token_exp_minutes),
            "iat": now
        }
        refresh_payload = {
            "user_id": payload.get("user_id"),
            "type": "refresh",
            "exp": now + datetime.timedelta(days=self.refresh_token_exp_days),
            "iat": now
        }

        access_token = jwt.encode(access_payload, self.secret_key, algorithm=self.algorithm)
        refresh_token = jwt.encode(refresh_payload, self.secret_key, algorithm=self.algorithm)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token
        }

    def decode_token(self, token: str):
        """
        Giải mã token, trả về payload nếu hợp lệ.
        """
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            raise ValueError("Token đã hết hạn")
        except jwt.InvalidTokenError:
            raise ValueError("Token không hợp lệ")

    def refresh_access_token(self, refresh_token: str):
        """
        Sinh access token mới từ refresh token hợp lệ.
        """
        payload = self.decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise ValueError("Token không phải refresh token")

        new_payload = {
            "user_id": payload["user_id"],
            "username": payload.get("username"),
            "role": payload.get("role"),
            "tenant_id": payload.get("tenant_id"),
        }
        return self.generate_token(new_payload)
