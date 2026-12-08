from rest_framework import serializers

from .models import Orden, Avance


class OrdenSerializer(serializers.ModelSerializer):
    cantidad_planeada = serializers.IntegerField(min_value=1)
# campo "__all__" indica que se incluirán todos los campos del modelo en la serialización debe ir con doble __ se me olvida
    class Meta:
        model = Orden
        fields = "__all__"
        read_only_fields = ["cantidad_producida", "estado"]


class AvanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avance
        fields = "__all__"