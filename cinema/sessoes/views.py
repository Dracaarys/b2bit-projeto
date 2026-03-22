from datetime import timedelta

from django.db import transaction
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema

from cinema.salas.models import Assento
from cinema.salas.serializers import MapaAssentoSerializer
from .models import BloqueioAssento, Sessao
from .serializers import ReservaAssentoSerializer, SessaoSerializer

LOCK_DURATION_MINUTES = 10


class SessionByMovieListView(generics.ListAPIView):
	serializer_class = SessaoSerializer
	permission_classes = [AllowAny]

	def get_queryset(self):
		movie_id = self.kwargs['movie_id']
		return Sessao.objects.filter(filme_id=movie_id).select_related('filme', 'sala')


class SessionSeatMapView(APIView):
	permission_classes = [AllowAny]

	def get(self, request, session_id):
		sessao = generics.get_object_or_404(
			Sessao.objects.select_related('sala'),
			id=session_id,
		)
		now = timezone.now()
		assentos = Assento.objects.filter(sala_id=sessao.sala_id).order_by('numero_linha', 'numero_coluna')

		assentos_comprados_ids = set(
			generics.get_object_or_404(Sessao, id=session_id).ingressos.all().values_list('assento_id', flat=True)
		)
		bloqueios = {
			bloqueio.assento_id: bloqueio.expira_em
			for bloqueio in BloqueioAssento.objects.filter(sessao_id=session_id, expira_em__gt=now)
		}

		data = []
		for assento in assentos:
			if assento.id in assentos_comprados_ids:
				status_name = 'comprado'
				reservado_ate = None
			elif assento.id in bloqueios:
				status_name = 'reservado'
				reservado_ate = bloqueios[assento.id]
			else:
				status_name = 'disponivel'
				reservado_ate = None

			data.append(
				{
					'id': assento.id,
					'numero_linha': assento.numero_linha,
					'numero_coluna': assento.numero_coluna,
					'rotulo': assento.rotulo,
					'status': status_name,
					'reservado_ate': reservado_ate,
				}
			)

		serializer = MapaAssentoSerializer(data, many=True)
		return Response(serializer.data)


class ReserveSeatView(APIView):
	@extend_schema(
		request=ReservaAssentoSerializer,
		responses={
			200: {
				'type': 'object',
				'properties': {
					'detail': {'type': 'string'},
					'assento_id': {'type': 'integer'},
					'expira_em': {'type': 'string', 'format': 'date-time'},
				},
			},
		},
	)
	def post(self, request, session_id):
		serializer = ReservaAssentoSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)

		sessao = generics.get_object_or_404(Sessao.objects.select_related('sala'), id=session_id)
		assento = generics.get_object_or_404(Assento, id=serializer.validated_data['assento_id'])

		if assento.sala_id != sessao.sala_id:
			return Response(
				{'detail': 'Assento nao pertence ao auditorio da sessao.'},
				status=status.HTTP_400_BAD_REQUEST,
			)

		now = timezone.now()
		expira_em = now + timedelta(minutes=LOCK_DURATION_MINUTES)

		with transaction.atomic():
			from cinema.ingressos.models import Ingresso
			if Ingresso.objects.select_for_update().filter(sessao=sessao, assento=assento).exists():
				return Response(
					{'detail': 'Assento ja foi comprado.'},
					status=status.HTTP_409_CONFLICT,
				)

			bloqueio_existente = (
				BloqueioAssento.objects.select_for_update()
				.filter(sessao=sessao, assento=assento)
				.first()
			)

			if (
				bloqueio_existente
				and bloqueio_existente.expira_em > now
				and bloqueio_existente.usuario_id != request.user.id
			):
				return Response(
					{'detail': 'Assento reservado temporariamente por outro usuario.'},
					status=status.HTTP_409_CONFLICT,
				)

			if bloqueio_existente:
				bloqueio_existente.usuario = request.user
				bloqueio_existente.expira_em = expira_em
				bloqueio_existente.save(update_fields=['usuario', 'expira_em'])
			else:
				BloqueioAssento.objects.create(
					sessao=sessao,
					assento=assento,
					usuario=request.user,
					expira_em=expira_em,
				)

		return Response(
			{
				'detail': 'Assento reservado temporariamente com sucesso.',
				'assento_id': assento.id,
				'expira_em': expira_em,
			}
		)
