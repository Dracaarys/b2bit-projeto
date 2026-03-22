from django.urls import path

from .views import CheckoutView, MyTicketsView

urlpatterns = [
    path('<int:session_id>/checkout/', CheckoutView.as_view(), name='checkout_sessao'),
    path('meus/', MyTicketsView.as_view(), name='meus_ingressos'),
]
