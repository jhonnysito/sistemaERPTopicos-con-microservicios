from tenant.models import ModeloBaseTenant
from django.db import models

class Producto(ModeloBaseTenant):
    nombre = models.CharField(max_length=100)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    stock_actual = models.IntegerField(default=0)

    def __str__(self):
        return self.nombre