from django.urls import path
from django.views.generic import RedirectView, TemplateView

from . import views

app_name = 'usuarios'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='usuarios:login', permanent=False)),
    path(
        'login/',
        TemplateView.as_view(template_name='usuarios/login.html'),
        name='login',
    ),
    path(
        'recuperar-senha/',
        TemplateView.as_view(template_name='usuarios/recuperar_senha.html'),
        name='recuperar_senha',
    ),
    path('buscar-cep/', views.buscar_cep, name='buscar_cep'),

    path('login/', views.login_view, name='login'),

    path('logout/', views.logout_view, name='logout'),
]
