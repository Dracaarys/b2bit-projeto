from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import RegisterView

urlpatterns = [
    path('cadastro/', RegisterView.as_view(), name='cadastro'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('atualizar-token/', TokenRefreshView.as_view(), name='atualizar_token'),
]
