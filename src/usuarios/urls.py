from django.urls import path
from django.views.generic import RedirectView, TemplateView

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
]
