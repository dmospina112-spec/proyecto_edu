from django.db import models

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100, default="Sin nombre")
    documento_identidad = models.CharField(max_length=20)
    grado = models.CharField(max_length=20)
    grupo = models.CharField(max_length=10)

    def __str__(self):
        return self.nombre