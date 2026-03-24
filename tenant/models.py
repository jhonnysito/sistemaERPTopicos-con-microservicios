from django.db import models

class Tenant(models.Model):
    nombre_empresa = models.CharField(max_length=100)
    subdominio = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.nombre_empresa

class ModeloBaseTenant(models.Model):
    # Esto no crea una tabla por sí solo, es un "molde"
    tenant = models.ForeignKey(Tenant, on_delete=models.CASCADE)

    class Meta:
        abstract = True