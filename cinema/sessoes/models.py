from django.conf import settings
from django.db import models

from cinema.filmes.models import Filme
from cinema.salas.models import Sala


class Sessao(models.Model):
	filme = models.ForeignKey(Filme, on_delete=models.CASCADE, related_name='sessoes')
	sala = models.ForeignKey(
		Sala,
		on_delete=models.PROTECT,
		related_name='sessoes',
	)
	inicia_em = models.DateTimeField()

	class Meta:
		ordering = ['inicia_em']

	def __str__(self):
		return f'{self.filme.titulo} - {self.inicia_em:%d/%m/%Y %H:%M}'


class BloqueioAssento(models.Model):
	sessao = models.ForeignKey(Sessao, on_delete=models.CASCADE, related_name='bloqueios_assento')
	assento = models.ForeignKey('salas.Assento', on_delete=models.CASCADE, related_name='bloqueios')
	usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
	expira_em = models.DateTimeField()
	criado_em = models.DateTimeField(auto_now_add=True)

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=['sessao', 'assento'],
				name='bloqueio_unico_por_sessao_assento',
			)
		]
