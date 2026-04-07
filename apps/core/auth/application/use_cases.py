# apps/core/auth/application/use_cases.py
from apps.core.auth.domain.entities import Role

class AuthenticateUser:
    def __init__(self, user_repo, token_service):
        self.user_repo = user_repo
        self.token_service = token_service

    def execute(self, username, password):
        # Lấy user từ repository
        user = self.user_repo.get_by_username(username)
        if not user:
            raise ValueError("Người dùng không tồn tại")

        # Kiểm tra mật khẩu
        if not self.user_repo.verify_password(user, password):
            raise ValueError("Sai thông tin đăng nhập")

        # Kiểm tra trạng thái hoạt động
        if not user.is_active:
            raise ValueError("Tài khoản đã bị vô hiệu hóa")

        # Sinh JWT token kèm role và tenant_id
        token_payload = {
            "user_id": user.id,
            "username": user.username,
            "role": user.role.value,
            "tenant_id": user.tenant_id
        }
        token = self.token_service.generate_token(token_payload)

        return {"user": user, "token": token}
