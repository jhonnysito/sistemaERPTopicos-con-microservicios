from tenant.models import ModeloBaseTenant
from django.db import models
from inventario.models import Producto
import datetime

class Compra(ModeloBaseTenant):
    fecha = models.DateTimeField(auto_now_add=True)
    proveedor = models.CharField(max_length=100)
    total = models.DecimalField(max_digits=10, decimal_places=2)

class DetalleCompra(ModeloBaseTenant):
    compra = models.ForeignKey(Compra, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    precioCompra = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    fechaEntrada = models.DateField(default=datetime.date.today)
    subTotal = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    def save(self, *args, **kwargs):
        # Calcular subTotal automáticamente antes de guardar
        self.subTotal = self.cantidad * self.precioCompra
        super().save(*args, **kwargs)