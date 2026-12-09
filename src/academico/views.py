from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from usuarios.views import acesso_negado
# Create your views here.

@login_required(login_url='usuarios:login')
def aluno_inicio(request):
    if request.user.perfil != 'ALUNO':
        return acesso_negado(request)
    return render(request, 'academico/aluno/inicio.html')


@login_required(login_url='usuarios:login')
def aluno_conteudo(request):
    if request.user.perfil != 'ALUNO':
        return acesso_negado(request)
    return render(request, 'academico/aluno/conteudo.html')


@login_required(login_url='usuarios:login')
def aluno_notas(request):
    if request.user.perfil != 'ALUNO':
        return acesso_negado(request)
    return render(request, 'academico/aluno/notas_frequencia.html')


@login_required(login_url='usuarios:login')
def professor_inicio(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    return render(request, 'academico/professor/inicio.html')


@login_required(login_url='usuarios:login')
def professor_conteudo(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    return render(request, 'academico/professor/conteudo.html')


@login_required(login_url='usuarios:login')
def professor_notas(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    return render(request, 'academico/professor/notas.html')


@login_required(login_url='usuarios:login')
def professor_frequencia(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    return render(request, 'academico/professor/frequencia.html')


@login_required(login_url='usuarios:login')
def professor_relatorios(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    return render(request, 'academico/professor/relatorios.html')


@login_required(login_url='usuarios:login')
def coordenacao_inicio(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    return render(request, 'academico/coordenacao/inicio.html')