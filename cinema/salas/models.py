from django.db import models


class Sala(models.Model):
	nome = models.CharField(max_length=80, unique=True)
	total_linhas = models.PositiveSmallIntegerField()
	total_colunas = models.PositiveSmallIntegerField()

	class Meta:
		ordering = ['nome']

	def __str__(self):
		return self.nome

	def save(self, *args, **kwargs):
		is_new = self._state.adding
		super().save(*args, **kwargs)

		if is_new:
			assentos = [
				Assento(
					sala=self,
					numero_linha=numero_linha,
					numero_coluna=numero_coluna,
				)
				for numero_linha in range(1, self.total_linhas + 1)
				for numero_coluna in range(1, self.total_colunas + 1)
			]
			Assento.objects.bulk_create(assentos)


class Assento(models.Model):
	sala = models.ForeignKey(
		Sala,
		on_delete=models.CASCADE,
		related_name='assentos',
	)
	numero_linha = models.PositiveSmallIntegerField()
	numero_coluna = models.PositiveSmallIntegerField()

	class Meta:
		constraints = [
			models.UniqueConstraint(
				fields=['sala', 'numero_linha', 'numero_coluna'],
				name='assento_unico_por_posicao_sala',
			)
		]
		ordering = ['numero_linha', 'numero_coluna']

	@property
	def rotulo(self):
		return f'R{self.numero_linha}C{self.numero_coluna}'

	def __str__(self):
		return f'{self.sala.nome} - {self.rotulo}'
