# apps/core/auth/permissions.py
from rest_framework.permissions import BasePermission
from apps.core.auth.domain.entities import Role

class RolePermission(BasePermission):
    """
    Permission class kiểm tra role của user.
    Sử dụng trong APIView: permission_classes = [RolePermission.for_roles([Role.SUPERADMIN])]
    """

    def __init__(self, allowed_roles=None):
        self.allowed_roles = allowed_roles or []

    def has_permission(self, request, view):
        # Nếu chưa đăng nhập hoặc không có user
        if not hasattr(request, "user") or request.user is None:
            return False

        # Nếu user không có role hợp lệ
        if request.user.role not in self.allowed_roles:
            return False

        return True

    @classmethod
    def for_roles(cls, roles):
        """
        Factory method để tạo permission với danh sách role cụ thể.
        Ví dụ: permission_classes = [RolePermission.for_roles([Role.SUPERADMIN, Role.TENANT_ADMIN])]
        """
        return cls(allowed_roles=roles)
