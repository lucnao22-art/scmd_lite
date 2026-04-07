# apps/core/middleware/tenant_resolver.py
from django.db import connection

class TenantResolverMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        host = request.get_host().split(':')[0]
        tenant = self.extract_tenant_from_host(host)
        if tenant:
            connection.set_schema(tenant)
            request.tenant = tenant
        else:
            connection.set_schema('public')
        return self.get_response(request)

    def extract_tenant_from_host(self, host):
        parts = host.split('.')
        return parts[0] if parts[0] not in ['localhost', '127'] else None
