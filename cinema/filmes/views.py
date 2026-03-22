from rest_framework import generics
from rest_framework.permissions import AllowAny

from .models import Filme
from .serializers import FilmeSerializer


class MovieListView(generics.ListAPIView):
	serializer_class = FilmeSerializer
	permission_classes = [AllowAny]
	queryset = Filme.objects.filter(ativo=True).order_by('titulo')
