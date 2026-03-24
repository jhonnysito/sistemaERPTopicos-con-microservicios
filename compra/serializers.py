from rest_framework import serializers
from .models import Compra, DetalleCompra, Producto

class DetalleCompraSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetalleCompra
        fields = '__all__'
        extra_kwargs = {
            'compra': {'required': False},
            'tenant': {'required': False}
        }

class CompraSerializer(serializers.ModelSerializer):
    detalles = DetalleCompraSerializer(many=True)

    class Meta:
        model = Compra
        fields = '__all__'

    def create(self, validated_data):
        detalles_data = validated_data.pop('detalles')
        compra = Compra.objects.create(**validated_data)

        for detalle_data in detalles_data:
            producto = detalle_data['producto']

            # 🔼 AUMENTAR STOCK
            producto.stock_actual += detalle_data['cantidad']
            producto.save()

            # ✅ CREAR DETALLE con tenant y compra
            DetalleCompra.objects.create(
                compra=compra,
                tenant=compra.tenant,
                **detalle_data
            )

        return compra