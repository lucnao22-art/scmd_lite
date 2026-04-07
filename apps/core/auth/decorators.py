# apps/core/auth/decorators.py
from functools import wraps
from django.http import JsonResponse
from apps.core.auth.domain.entities import Role

def role_required(allowed_roles):
    """
    Decorator kiểm tra role trước khi vào view.
    Ví dụ: @role_required([Role.SUPERADMIN, Role.TENANT_ADMIN])
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user:
                return JsonResponse({"status": "error", "message": "Chưa đăng nhập"}, status=401)

            if request.user.role not in allowed_roles:
                return JsonResponse({"status": "error", "message": "Không có quyền truy cập"}, status=403)

            return view_func(request, *args, **kwargs)
        return _wrapped_view
    return decorator
