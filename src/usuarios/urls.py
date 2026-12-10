from django.urls import path
from django.views.generic import RedirectView, TemplateView

from . import views

app_name = 'usuarios'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='usuarios:login', permanent=False)),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path(
        'recuperar-senha/',
        TemplateView.as_view(template_name='usuarios/recuperar_senha.html'),
        name='recuperar_senha',
    ),
    path('buscar-cep/', views.buscar_cep, name='buscar_cep'),
    path('coordenacao/usuarios/', views.listar_usuarios, name='listar_usuarios'),
    path('coordenacao/usuarios/cadastrar/<str:perfil>/', views.cadastrar_usuario, name='cadastrar_usuario'),
    path('coordenacao/usuarios/alterar/<int:id>/', views.alterar_usuario, name='alterar_usuario'),
    path('coordenacao/usuarios/inativar/<int:id>/', views.inativar_usuario, name='inativar_usuario'),
    path('coordenacao/usuarios/reativar/<int:id>/', views.reativar_usuario, name='reativar_usuario'),
]
