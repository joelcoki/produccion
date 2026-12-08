from django.db import transaction

from .models import Orden, Avance


def registrar_avance(orden_id, cantidad):
    # atomic: se guarda todo o nada
    with transaction.atomic():
        
        # Aparta la orden mientras la actualizamos se debe de hacer asi, segun los RF
        orden = Orden.objects.select_for_update().get(id=orden_id)

        if type(cantidad) is not int or cantidad <= 0:
            raise ValueError("La cantidad debe ser un entero mayor que cero.")

        if orden.estado == "completada":
            raise ValueError("La orden ya está completada.")

        if orden.cantidad_producida + cantidad > orden.cantidad_planeada:
            raise ValueError("La cantidad supera lo planeado.")

        orden.cantidad_producida += cantidad

        if orden.cantidad_producida == orden.cantidad_planeada:
            orden.estado = "completada"
        else:
            orden.estado = "en_proceso"

        orden.save()

        return Avance.objects.create(orden=orden, cantidad=cantidad)
    #Osea, si algo falla, no se guarda nada, ni la orden ni el avance.
    #NOTA: requiere optimizacion .