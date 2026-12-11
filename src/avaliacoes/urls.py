from django.urls import path

from . import views

app_name = 'avaliacoes'

urlpatterns = [
    path('professor/alocacao/<int:id>/notas/', views.lancar_nota, name='lancar_nota'),
    path('professor/notas/alterar/<int:id>/', views.alterar_nota, name='alterar_nota'),
    path('professor/alocacao/<int:id>/frequencia/', views.lancar_frequencia, name='lancar_frequencia'),
    path('professor/alocacao/<int:id>/observacao/', views.registrar_observacao, name='registrar_observacao'),
    path('professor/alocacao/<int:id>/relatorio/', views.relatorio_turma, name='relatorio_turma'),
]