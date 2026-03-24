from rest_framework import viewsets
from .models import Producto
from .serializers import ProductoSerializer

class ProductoViewSet(viewsets.ModelViewSet):
    # Definimos el conjunto de datos inicial
    queryset = Producto.objects.all()
    # Asignamos el serializer que creamos arriba
    serializer_class = ProductoSerializer