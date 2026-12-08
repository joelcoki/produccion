from rest_framework import serializers

from .models import Orden, Avance


class OrdenSerializer(serializers.ModelSerializer):
    cantidad_planeada = serializers.IntegerField(min_value=1)

    class Meta:
        model = Orden
        fields = "__all__"
        read_only_fields = ["cantidad_producida", "estado"]


class AvanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avance
        fields = "__all__"