from django.db import models


class Filme(models.Model):
	titulo = models.CharField(max_length=200)
	sinopse = models.TextField(blank=True)
	duracao_minutos = models.PositiveIntegerField()
	ativo = models.BooleanField(default=True)
	criado_em = models.DateTimeField(auto_now_add=True)

	class Meta:
		ordering = ['titulo']

	def __str__(self):
		return self.titulo
