from django.contrib import admin

from cinema.filmes.models import Filme
from cinema.salas.models import Assento, Sala
from cinema.sessoes.models import BloqueioAssento, Sessao
from cinema.ingressos.models import Ingresso


admin.site.register(Filme)
admin.site.register(Sala)
admin.site.register(Assento)
admin.site.register(Sessao)
admin.site.register(BloqueioAssento)
admin.site.register(Ingresso)
