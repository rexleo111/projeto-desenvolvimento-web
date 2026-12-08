from django.urls import path
from django.views.generic import TemplateView

app_name = 'academico'

urlpatterns = [
    path(
        'aluno/',
        TemplateView.as_view(template_name='academico/aluno/inicio.html'),
        name='aluno_inicio',
    ),
    path(
        'aluno/conteudo/',
        TemplateView.as_view(template_name='academico/aluno/conteudo.html'),
        name='aluno_conteudo',
    ),
    path(
        'aluno/notas/',
        TemplateView.as_view(template_name='academico/aluno/notas_frequencia.html'),
        name='aluno_notas',
    ),
]
