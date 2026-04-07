# apps/tenants/patrol/infrastructure/models.py
from django.db import models

class Patrol(models.Model):
    id = models.AutoField(primary_key=True)
    officer_name = models.CharField(max_length=255)
    patrol_time = models.DateTimeField()
    location = models.CharField(max_length=255)
    notes = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "patrols"
        verbose_name = "Patrol"
        verbose_name_plural = "Patrols"

    def __str__(self):
        return f"{self.officer_name} - {self.patrol_time}"
