from django.db import models

# Create your models here.

from django.db import models

class Usuario(models.Model):
    usuario = models.CharField(max_length=50)
    clave = models.CharField(max_length=100)
    rol = models.CharField(max_length=20)
    carrito_pendiente = models.JSONField(default=list)

    def __str__(self):
        return self.usuario
    
class Videojuego(models.Model):
    nombre = models.CharField(max_length=100)
    anio = models.IntegerField()
    genero = models.CharField(max_length=50)
    plataforma = models.CharField(max_length=50)
    cuenta_online = models.BooleanField(default=False)

    # lógica del sistema
    precio = models.IntegerField(default=0)
    existencias = models.IntegerField(default=0)
    ingreso_sistema = models.BooleanField(default=False)  # aprobado o no

    def __str__(self):
        return self.nombre