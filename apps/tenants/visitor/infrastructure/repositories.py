# apps/tenants/visitor/infrastructure/repositories.py
from apps.tenants.visitor.infrastructure.models import VisitorModel

class VisitorRepository:
    def create(self, name, purpose, check_in):
        visitor = VisitorModel.objects.create(
            name=name,
            purpose=purpose,
            check_in=check_in
        )
        return visitor.to_entity()

    def checkout(self, visitor_id, check_out):
        visitor = VisitorModel.objects.get(id=visitor_id)
        visitor.check_out = check_out
        visitor.save()
        return visitor.to_entity()
