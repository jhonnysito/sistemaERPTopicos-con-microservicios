from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet

# Creamos el router
router = DefaultRouter()
# Registramos el endpoint 'productos'
router.register(r'productos', ProductoViewSet)

urlpatterns = [
    # Incluimos las rutas generadas por el router
    path('', include(router.urls)),
]