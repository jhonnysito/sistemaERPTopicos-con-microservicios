from tenant.models import ModeloBaseTenant
from django.db import models

class Cliente(ModeloBaseTenant):
    nombre = models.CharField(max_length=100)
    ci = models.CharField(max_length=15, unique=True, verbose_name="Cédula de Identidad")

    def __str__(self):
        return f"{self.nombre} ({self.ci})"