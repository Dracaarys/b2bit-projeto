from django.db import transaction
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from drf_spectacular.utils import extend_schema

from cinema.sessoes.models import BloqueioAssento, Sessao
from .models import Ingresso
from .serializers import CheckoutSerializer, IngressoSerializer


class CheckoutView(APIView):
	@extend_schema(
		request=CheckoutSerializer,
		responses={201: IngressoSerializer(many=True)},
	)
	def post(self, request, session_id):
		serializer = CheckoutSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)

		assentos_ids = list(dict.fromkeys(serializer.validated_data['assentos_ids']))
		sessao = generics.get_object_or_404(Sessao, id=session_id)
		now = timezone.now()

		with transaction.atomic():
			bloqueios_ativos = list(
				BloqueioAssento.objects.select_for_update()
				.filter(
					sessao=sessao,
					usuario=request.user,
					assento_id__in=assentos_ids,
					expira_em__gt=now,
				)
				.select_related('assento')
			)

			if len(bloqueios_ativos) != len(assentos_ids):
				return Response(
					{'detail': 'Todos os assentos devem estar reservados por voce e com lock ativo.'},
					status=status.HTTP_400_BAD_REQUEST,
				)

			if Ingresso.objects.select_for_update().filter(sessao=sessao, assento_id__in=assentos_ids).exists():
				return Response(
					{'detail': 'Um ou mais assentos ja foram comprados.'},
					status=status.HTTP_409_CONFLICT,
				)

			ingressos = [
				Ingresso(sessao=sessao, assento=bloqueio.assento, usuario=request.user)
				for bloqueio in bloqueios_ativos
			]
			Ingresso.objects.bulk_create(ingressos)
			BloqueioAssento.objects.filter(sessao=sessao, assento_id__in=assentos_ids).delete()

		ingressos_criados = Ingresso.objects.filter(
			sessao=sessao,
			usuario=request.user,
			assento_id__in=assentos_ids,
		).select_related('sessao__filme', 'assento')
		response_serializer = IngressoSerializer(ingressos_criados, many=True)
		return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class MyTicketsView(generics.ListAPIView):
	serializer_class = IngressoSerializer

	def get_queryset(self):
		status_filter = self.request.query_params.get('status', 'todos')
		now = timezone.now()

		queryset = Ingresso.objects.filter(usuario=self.request.user).select_related(
			'sessao__filme',
			'assento',
		)

		if status_filter == 'proximos':
			queryset = queryset.filter(sessao__inicia_em__gte=now)
		elif status_filter == 'historico':
			queryset = queryset.filter(sessao__inicia_em__lt=now)

		return queryset.order_by('-comprado_em')
