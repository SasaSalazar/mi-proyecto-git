from django.db import models

# Create your models here.

class Usuario(models.Model):
    id = models.AutoField(primary_key=True)  # ID autoincremental
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(max_length=150)
    telefono = models.CharField(max_length=20)
    carrera = models.CharField(max_length=100)
    materia = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

