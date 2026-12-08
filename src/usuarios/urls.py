from django.urls import path
from . import views

urlpatterns = [
    path("buscar-cep/", views.buscar_cep, name="buscar_cep"),
]
