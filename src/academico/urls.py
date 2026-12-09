from django.urls import path

from . import views

app_name = 'academico'

urlpatterns = [
    path('aluno/', views.aluno_inicio, name='aluno_inicio'),
    path('aluno/conteudo/', views.aluno_conteudo, name='aluno_conteudo'),
    path('aluno/notas/', views.aluno_notas, name='aluno_notas'),
    path('professor/', views.professor_inicio, name='professor_inicio'),
    path('coordenacao/', views.coordenacao_inicio, name='coordenacao_inicio'),
]
