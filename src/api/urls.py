from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from .views import BoletimListAPIView, TurmaListAPIView

urlpatterns = [
    path('auth/token/', obtain_auth_token, name='api-token'),
    path('turmas/', TurmaListAPIView.as_view(), name='api-turmas'),
    path('boletim/', BoletimListAPIView.as_view(), name='api-boletim'),
]