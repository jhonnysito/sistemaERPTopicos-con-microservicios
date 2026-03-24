from rest_framework import serializers
from .models import Producto

class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        # Usamos '__all__' para exponer todos los campos del modelo Producto
        fields = '__all__'