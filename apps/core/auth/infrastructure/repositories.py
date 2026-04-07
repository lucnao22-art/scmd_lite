# apps/core/auth/infrastructure/repositories.py
from apps.core.auth.infrastructure.models import UserModel
from django.contrib.auth.hashers import check_password

class UserRepository:
    def get_by_username(self, username: str):
        """
        Lấy thông tin người dùng theo username và chuyển thành UserEntity.
        """
        try:
            return UserModel.objects.get(username=username).to_entity()
        except UserModel.DoesNotExist:
            return None

    def get_by_id(self, user_id: str):
        """
        Lấy thông tin người dùng theo ID.
        """
        try:
            return UserModel.objects.get(id=user_id).to_entity()
        except UserModel.DoesNotExist:
            return None

    def verify_password(self, user_entity, password: str) -> bool:
        """
        Kiểm tra mật khẩu người dùng dựa trên UserEntity.
        """
        try:
            user_model = UserModel.objects.get(id=user_entity.id)
            return check_password(password, user_model.password)
        except UserModel.DoesNotExist:
            return False

    def create_user(self, username: str, email: str, password: str, role: str, tenant_id: str = None):
        """
        Tạo mới người dùng và trả về UserEntity.
        """
        user_model = UserModel.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role,
            tenant_id=tenant_id
        )
        return user_model.to_entity()
