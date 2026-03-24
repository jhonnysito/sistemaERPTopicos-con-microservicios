from tenant.models import ModeloBaseTenant
from django.db import models
from cliente.models import Cliente
from inventario.models import Producto
import datetime

class Venta(ModeloBaseTenant):
    fecha = models.DateTimeField(auto_now_add=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    total = models.DecimalField(max_digits=10, decimal_places=2)


class DetalleVenta(ModeloBaseTenant):
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.IntegerField()
    precioVenta = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    fechaSalida = models.DateField(default=datetime.date.today)
    subTotal = models.DecimalField(max_digits=12, decimal_places=2, blank=True, null=True)

    def save(self, *args, **kwargs):
        # Calcular subTotal automáticamente antes de guardar
        self.subTotal = self.cantidad * self.precioVenta
        super().save(*args, **kwargs)