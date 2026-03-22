from django.urls import path

from .views import (
    SessionByMovieListView,
    SessionSeatMapView,
    ReserveSeatView,
)

urlpatterns = [
    path('<int:movie_id>/sessoes/', SessionByMovieListView.as_view(), name='sessoes_por_filme'),
    path('<int:session_id>/assentos/', SessionSeatMapView.as_view(), name='mapa_assentos_sessao'),
    path('<int:session_id>/reservar/', ReserveSeatView.as_view(), name='reservar_assento'),
]
