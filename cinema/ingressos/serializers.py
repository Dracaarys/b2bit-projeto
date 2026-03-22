from rest_framework import serializers

from .models import Ingresso


class CheckoutSerializer(serializers.Serializer):
    assentos_ids = serializers.ListField(
        child=serializers.IntegerField(),
        allow_empty=False,
    )


class IngressoSerializer(serializers.ModelSerializer):
    filme_titulo = serializers.CharField(source='sessao.filme.titulo', read_only=True)
    inicia_em = serializers.DateTimeField(source='sessao.inicia_em', read_only=True)
    assento_rotulo = serializers.CharField(source='assento.rotulo', read_only=True)

    class Meta:
        model = Ingresso
        fields = [
            'id',
            'codigo_ingresso',
            'filme_titulo',
            'inicia_em',
            'assento',
            'assento_rotulo',
            'comprado_em',
        ]
