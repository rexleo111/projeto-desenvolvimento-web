from django.urls import path

from . import views

app_name = 'academico'

urlpatterns = [
    path('aluno/', views.aluno_inicio, name='aluno_inicio'),
    path('aluno/conteudo/', views.aluno_conteudo, name='aluno_conteudo'),
    path('aluno/notas/', views.aluno_notas, name='aluno_notas'),
    path('professor/', views.professor_inicio, name='professor_inicio'),
    path('professor/conteudo/', views.professor_conteudo, name='professor_conteudo'),
    path('professor/notas/', views.professor_notas, name='professor_notas'),
    path('professor/frequencia/', views.professor_frequencia, name='professor_frequencia'),
    path('professor/relatorios/', views.professor_relatorios, name='professor_relatorios'),
    path('coordenacao/', views.coordenacao_inicio, name='coordenacao_inicio'),
    path('coordenacao/disciplinas/', views.listar_disciplinas, name='listar_disciplinas'),
    path(
        'coordenacao/disciplinas/cadastrar/',
        views.cadastrar_disciplina,
        name='cadastrar_disciplina',
    ),
    path(
        'coordenacao/disciplinas/alterar/<int:id>/',
        views.alterar_disciplina,
        name='alterar_disciplina',
    ),
    path(
        'coordenacao/disciplinas/excluir/<int:id>/',
        views.excluir_disciplina,
        name='excluir_disciplina',
    ),
    path('coordenacao/turmas/', views.listar_turmas, name='listar_turmas'),
    path('coordenacao/turmas/cadastrar/', views.cadastrar_turma, name='cadastrar_turma'),
    path('coordenacao/turmas/alterar/<int:id>/', views.alterar_turma, name='alterar_turma'),
    path('coordenacao/turmas/inativar/<int:id>/', views.inativar_turma, name='inativar_turma'),
    path('coordenacao/turmas/reativar/<int:id>/', views.reativar_turma, name='reativar_turma'),
    path('coordenacao/matriculas/', views.coordenacao_matriculas, name='coordenacao_matriculas'),
    path('coordenacao/alocacoes/professor/', views.alocar_professor, name='alocar_professor'),
    path('coordenacao/alocacoes/aluno/', views.matricular_aluno, name='matricular_aluno'),
    path('coordenacao/alocacoes/<int:id>/horarios/', views.cadastrar_horario, name='cadastrar_horario'),
    path(
        'coordenacao/alocacoes/relatorios/',
        views.coordenacao_alocacoes_relatorios,
        name='coordenacao_alocacoes_relatorios',
    ),
    path('coordenacao/relatorios/', views.coordenacao_relatorios, name='coordenacao_relatorios'),
]