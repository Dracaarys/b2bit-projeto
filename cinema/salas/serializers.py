from rest_framework import serializers

from .models import Assento


class MapaAssentoSerializer(serializers.ModelSerializer):
    status = serializers.CharField()
    reservado_ate = serializers.DateTimeField(allow_null=True)
    rotulo = serializers.CharField(read_only=True)

    class Meta:
        model = Assento
        fields = ['id', 'numero_linha', 'numero_coluna', 'rotulo', 'status', 'reservado_ate']
