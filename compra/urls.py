from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CompraCreateAPIView


urlpatterns = [
     path('compraCreate/', CompraCreateAPIView.as_view(), name='compra-create'),
]