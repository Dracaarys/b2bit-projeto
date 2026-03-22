import uuid

from django.conf import settings
from django.db import models

from cinema.sessoes.models import Sessao
from cinema.salas.models import Assento


class Ingresso(models.Model):
	sessao = models.ForeignKey(Sessao, on_delete=models.CASCADE, related_name='ingressos')
	assento = models.ForeignKey(Assento, on_delete=models.PROTECT, related_name='ingressos')
	usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ingressos')
	codigo_ingresso = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
	comprado_em = models.DateTimeField(auto_now_add=True)

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=['sessao', 'assento'],
				name='ingresso_unico_por_sessao_assento',
			)
		]
		ordering = ['-comprado_em']

	def __str__(self):
		return f'{self.codigo_ingresso} - {self.usuario}'
