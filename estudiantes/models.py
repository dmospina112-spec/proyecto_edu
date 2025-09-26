from django.db import models

class Estudiante(models.Model):
    nombre_alumno = models.CharField(max_length=100)
    documento_identidad = models.CharField(max_length=20, unique=True)
    grado = models.CharField(max_length=10)
    grupo = models.CharField(max_length=10)

    def __str__(self):
        return self.nombre_alumno