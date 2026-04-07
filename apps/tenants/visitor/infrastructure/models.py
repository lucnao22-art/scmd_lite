# apps/tenants/visitor/infrastructure/models.py
from django.db import models

class VisitorModel(models.Model):
    name = models.CharField(max_length=100)
    purpose = models.TextField()
    check_in = models.DateTimeField(auto_now_add=True)
    check_out = models.DateTimeField(null=True, blank=True)

    def to_entity(self):
        from apps.tenants.visitor.domain.entities import Visitor
        return Visitor(
            id=self.id,
            name=self.name,
            purpose=self.purpose,
            check_in=self.check_in,
            check_out=self.check_out
        )
