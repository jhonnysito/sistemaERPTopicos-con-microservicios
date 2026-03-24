from rest_framework import serializers
from inventario.models import Producto
from .models import Venta, DetalleVenta

class DetalleVentaSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetalleVenta
        fields = '__all__'

class VentaSerializer(serializers.ModelSerializer):
    detalles = DetalleVentaSerializer(many=True)

    class Meta:
        model = Venta
        fields = '__all__'

    def create(self, validated_data):
        detalles_data = validated_data.pop('detalles')
        venta = Venta.objects.create(**validated_data)

        for detalle_data in detalles_data:
            producto = Producto.objects.get(id=detalle_data['producto'].id)
            # Disminuir stock_actual
            producto.stock_actual -= detalle_data['cantidad']
            producto.save()

            # Crear detalle
            DetalleVenta.objects.create(venta=venta, **detalle_data)

        return venta