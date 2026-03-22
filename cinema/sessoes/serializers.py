from rest_framework import serializers

from .models import Sessao


class SessaoSerializer(serializers.ModelSerializer):
    filme_titulo = serializers.CharField(source='filme.titulo', read_only=True)
    sala_nome = serializers.CharField(source='sala.nome', read_only=True)

    class Meta:
        model = Sessao
        fields = ['id', 'filme', 'filme_titulo', 'sala', 'sala_nome', 'inicia_em']


class ReservaAssentoSerializer(serializers.Serializer):
    assento_id = serializers.IntegerField()
