from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from usuarios.views import acesso_negado
from .forms import DisciplinaForm
from .models import Disciplina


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


@login_required(login_url='usuarios:login')
def listar_disciplinas(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    disciplinas = Disciplina.objects.all()
    return render(
        request,
        'academico/coordenacao/listar_disciplinas.html',
        {'disciplinas': disciplinas},
    )


@login_required(login_url='usuarios:login')
def cadastrar_disciplina(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    if request.POST:
        form = DisciplinaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Disciplina cadastrada com sucesso.')
            return redirect('academico:listar_disciplinas')
        messages.error(request, 'Erro no preenchimento do formulário.')
    else:
        form = DisciplinaForm()
    return render(request, 'academico/coordenacao/form_disciplina.html', {'form': form})


@login_required(login_url='usuarios:login')
def alterar_disciplina(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    disciplina = Disciplina.objects.get(pk=id)
    if request.POST:
        form = DisciplinaForm(request.POST, instance=disciplina)
        if form.is_valid():
            form.save()
            messages.success(request, 'Disciplina alterada com sucesso.')
            return redirect('academico:listar_disciplinas')
        messages.error(request, 'Erro no preenchimento do formulário.')
    else:
        form = DisciplinaForm(instance=disciplina)
    return render(
        request,
        'academico/coordenacao/form_disciplina.html',
        {'form': form, 'editar': True},
    )


@login_required(login_url='usuarios:login')
def excluir_disciplina(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    disciplina = Disciplina.objects.get(pk=id)

    if disciplina.turma_disciplinas.exists():
        messages.error(
            request,
            'Esta disciplina está alocada em uma turma e não pode ser excluída.',
        )
        return redirect('academico:listar_disciplinas')

    if request.POST:
        disciplina.delete()
        messages.success(request, 'Disciplina excluída com sucesso.')
        return redirect('academico:listar_disciplinas')
    return render(
        request,
        'academico/coordenacao/excluir_disciplina.html',
        {'disciplina': disciplina},
    )


@login_required(login_url='usuarios:login')
def coordenacao_turmas(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    return render(request, 'academico/coordenacao/turmas.html')


@login_required(login_url='usuarios:login')
def coordenacao_alocacoes(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    return render(request, 'academico/coordenacao/alocacoes.html')


@login_required(login_url='usuarios:login')
def coordenacao_alocacoes_relatorios(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    return render(request, 'academico/coordenacao/alocacoes_relatorios.html')


@login_required(login_url='usuarios:login')
def coordenacao_relatorios(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    return render(request, 'academico/coordenacao/relatorios.html')
