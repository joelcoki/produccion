from django.db import models


class Orden(models.Model):
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("en_proceso", "En proceso"),
        ("completada", "Completada"),
    ]

    folio = models.CharField(max_length=30, unique=True)
    producto = models.CharField(max_length=150)
    cantidad_planeada = models.PositiveIntegerField()
    cantidad_producida = models.PositiveIntegerField(default=0)
    estado = models.CharField(max_length=20, choices=ESTADOS, default="pendiente")
    fecha_creacion = models.DateTimeField(auto_now_add=True)


class Avance(models.Model):
    # Una orden tiene muchos avances cardinalidad 1 a muchos jaja esta vaina e seria goku
    orden = models.ForeignKey(Orden, on_delete=models.PROTECT, related_name="avances")
    cantidad = models.PositiveIntegerField()
    fecha_registro = models.DateTimeField(auto_now_add=True)