from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Orden
from .serializers import OrdenSerializer, AvanceSerializer
from .services import registrar_avance


# Ver y crear ordenes :v
class OrdenLista(generics.ListCreateAPIView):
    queryset = Orden.objects.all().order_by("-fecha_creacion")
    serializer_class = OrdenSerializer


# ver el historial y registrar avances
@api_view(["GET", "POST"])
def avances(request, orden_id):
    orden = get_object_or_404(Orden, id=orden_id)

    if request.method == "POST":
        try:
            registrar_avance(orden.id, request.data.get("cantidad"))
        except ValueError as error:
            return Response({"error": str(error)}, status=400)
        return Response({"mensaje": "Avance registrado."}, status=201)

    historial = orden.avances.all().order_by("-fecha_registro")
    return Response(AvanceSerializer(historial, many=True).data)