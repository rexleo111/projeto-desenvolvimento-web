from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from academico.models import Matricula, TurmaDisciplina
from usuarios.models import Aluno
from usuarios.views import acesso_negado
from .forms import FrequenciaForm, NotaForm, ObservacaoForm
from .models import Frequencia, Nota, ObservacaoPedagogica


@login_required(login_url='usuarios:login')
def lancar_nota(request, id):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    alocacao = TurmaDisciplina.objects.get(pk=id)
    if alocacao.professor_id != request.user.id or not alocacao.turma.ativa:
        return acesso_negado(request)
    matriculas = Matricula.objects.filter(turma=alocacao.turma)
    if request.POST:
        form = NotaForm(request.POST, instance=Nota(turma_disciplina=alocacao))
        form.fields['matricula'].queryset = matriculas
        if form.is_valid():
            form.save()
            messages.success(request, "Nota lançada com sucesso.")
            return redirect('avaliacoes:lancar_nota', id=alocacao.id)
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = NotaForm()
        form.fields['matricula'].queryset = matriculas
    notas = alocacao.notas.all()
    return render(
        request,
        'academico/professor/notas.html',
        {'alocacao': alocacao, 'form': form, 'notas': notas},
    )


@login_required(login_url='usuarios:login')
def alterar_nota(request, id):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    nota = Nota.objects.get(pk=id)
    alocacao = nota.turma_disciplina
    if alocacao.professor_id != request.user.id or not alocacao.turma.ativa:
        return acesso_negado(request)
    matriculas = Matricula.objects.filter(turma=alocacao.turma)
    if request.POST:
        form = NotaForm(request.POST, instance=nota)
        form.fields['matricula'].queryset = matriculas
        if form.is_valid():
            form.save()
            messages.success(request, "Nota alterada com sucesso.")
            return redirect('avaliacoes:lancar_nota', id=alocacao.id)
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = NotaForm(instance=nota)
        form.fields['matricula'].queryset = matriculas
    return render(
        request,
        'avaliacoes/professor/alterar_nota.html',
        {'alocacao': alocacao, 'form': form},
    )


@login_required(login_url='usuarios:login')
def lancar_frequencia(request, id):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    alocacao = TurmaDisciplina.objects.get(pk=id)
    if alocacao.professor_id != request.user.id or not alocacao.turma.ativa:
        return acesso_negado(request)
    matriculas = Matricula.objects.filter(turma=alocacao.turma)
    if request.POST:
        form = FrequenciaForm(request.POST, instance=Frequencia(turma_disciplina=alocacao))
        form.fields['matricula'].queryset = matriculas
        if form.is_valid():
            form.save()
            messages.success(request, "Frequência registrada com sucesso.")
            return redirect('avaliacoes:lancar_frequencia', id=alocacao.id)
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = FrequenciaForm()
        form.fields['matricula'].queryset = matriculas
    frequencias = alocacao.frequencia.all()
    return render(
        request,
        'academico/professor/frequencia.html',
        {'alocacao': alocacao, 'form': form, 'frequencias': frequencias},
    )


@login_required(login_url='usuarios:login')
def registrar_observacao(request, id):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    alocacao = TurmaDisciplina.objects.get(pk=id)
    if alocacao.professor_id != request.user.id or not alocacao.turma.ativa:
        return acesso_negado(request)
    if request.POST:
        form = ObservacaoForm(request.POST, instance=ObservacaoPedagogica(professor_id=request.user.id))
        form.fields['aluno'].queryset = Aluno.objects.filter(matriculas__turma=alocacao.turma)
        if form.is_valid():
            form.save()
            messages.success(request, "Observação registrada com sucesso.")
        else:
            messages.error(request, "Erro no preenchimento da observação.")
    return redirect('avaliacoes:lancar_nota', id=alocacao.id)


@login_required(login_url='usuarios:login')
def relatorio_turma(request, id):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    alocacao = TurmaDisciplina.objects.get(pk=id)
    if alocacao.professor_id != request.user.id or not alocacao.turma.ativa:
        return acesso_negado(request)
    relatorio = []
    for matricula in Matricula.objects.filter(turma=alocacao.turma):
        relatorio.append({
            'aluno': matricula.aluno,
            'media': matricula.calcular_media(alocacao),
            'frequencia': matricula.calcular_frequencia(alocacao),
        })
    return render(
        request,
        'academico/professor/relatorios.html',
        {'alocacao': alocacao, 'relatorio': relatorio},
    )