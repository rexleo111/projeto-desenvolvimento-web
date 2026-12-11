from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from avaliacoes.models import ObservacaoPedagogica
from usuarios.views import acesso_negado
from .forms import DisciplinaForm, HorarioAulaForm, MatriculaForm, TurmaDisciplinaForm, TurmaForm
from .models import DIAS_SEMANA, Disciplina, HorarioAula, Matricula, Turma, TurmaDisciplina


def obter_dados_aluno(request):
    matricula = (
        Matricula.objects.filter(aluno_id=request.user.id)
        .select_related('turma')
        .order_by('-turma__ativa', '-turma__ano_letivo', '-data_matricula')
        .first()
    )
    if not matricula:
        return None, [], None

    turma_disciplinas = list(
        matricula.turma.turma_disciplinas
        .select_related('disciplina', 'professor')
        .prefetch_related('horarios')
        .all()
    )
    disciplina_id = request.GET.get('disciplina')
    disciplina_atual = None
    if disciplina_id:
        for td in turma_disciplinas:
            if str(td.id) == str(disciplina_id):
                disciplina_atual = td
                break

    return matricula, turma_disciplinas, disciplina_atual


@login_required(login_url='usuarios:login')
def aluno_inicio(request):
    if request.user.perfil != 'ALUNO':
        return acesso_negado(request)

    matricula, turma_disciplinas, _ = obter_dados_aluno(request)
    ordem_dias = {codigo: indice for indice, (codigo, _) in enumerate(DIAS_SEMANA)}
    grade_horaria = []
    if matricula:
        horarios = (
            HorarioAula.objects.filter(turma_disciplina__turma=matricula.turma)
            .select_related('turma_disciplina__disciplina', 'turma_disciplina__professor')
        )
        grade_horaria = sorted(
            horarios,
            key=lambda h: (ordem_dias.get(h.dia_semana, 99), h.hora_inicio),
        )

    return render(
        request,
        'academico/aluno/inicio.html',
        {
            'matricula': matricula,
            'turma_disciplinas': turma_disciplinas,
            'grade_horaria': grade_horaria,
        },
    )


@login_required(login_url='usuarios:login')
def aluno_conteudo(request):
    if request.user.perfil != 'ALUNO':
        return acesso_negado(request)

    matricula, turma_disciplinas, disciplina_atual = obter_dados_aluno(request)
    if not disciplina_atual and turma_disciplinas:
        disciplina_atual = turma_disciplinas[0]

    observacoes = ObservacaoPedagogica.objects.filter(aluno_id=request.user.id).select_related('professor')
    if disciplina_atual:
        observacoes = observacoes.filter(professor=disciplina_atual.professor)

    return render(
        request,
        'academico/aluno/conteudo.html',
        {
            'matricula': matricula,
            'turma_disciplinas': turma_disciplinas,
            'disciplina_atual': disciplina_atual,
            'observacoes': observacoes,
        },
    )


@login_required(login_url='usuarios:login')
def aluno_notas(request):
    if request.user.perfil != 'ALUNO':
        return acesso_negado(request)

    matricula, turma_disciplinas, disciplina_atual = obter_dados_aluno(request)
    lista_exibir = [disciplina_atual] if disciplina_atual else turma_disciplinas
    boletim = []

    if matricula:
        for td in lista_exibir:
            notas = list(matricula.notas.filter(turma_disciplina=td))
            notas_parciais = [n.valor for n in notas if n.tipo == 'PARCIAL']
            notas_finais = [n.valor for n in notas if n.tipo == 'FINAL']
            media = matricula.calcular_media(td)
            frequencia = matricula.calcular_frequencia(td)
            total_aulas = matricula.frequencias.filter(turma_disciplina=td).count()

            if media is None:
                situacao = 'Em andamento'
            elif media >= 6 and (frequencia is None or frequencia >= 75):
                situacao = 'Aprovado'
            else:
                situacao = 'Reprovado'

            boletim.append({
                'turma_disciplina': td,
                'notas_parciais': notas_parciais,
                'notas_finais': notas_finais,
                'media': media,
                'frequencia': frequencia,
                'total_aulas': total_aulas,
                'situacao': situacao,
            })

    return render(
        request,
        'academico/aluno/notas_frequencia.html',
        {
            'matricula': matricula,
            'turma_disciplinas': turma_disciplinas,
            'disciplina_atual': disciplina_atual,
            'boletim': boletim,
        },
    )


@login_required(login_url='usuarios:login')
def professor_notas(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    messages.info(request, "Escolha uma turma para lançar as notas.")
    return redirect('academico:professor_inicio')


@login_required(login_url='usuarios:login')
def professor_frequencia(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    messages.info(request, "Escolha uma turma para registrar a frequência.")
    return redirect('academico:professor_inicio')


@login_required(login_url='usuarios:login')
def professor_relatorios(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    messages.info(request, "Escolha uma turma para acompanhar os relatórios.")
    return redirect('academico:professor_inicio')


@login_required(login_url='usuarios:login')
def professor_inicio(request):
    if request.user.perfil != 'PROFESSOR':
        return acesso_negado(request)
    alocacoes = TurmaDisciplina.objects.filter(professor_id=request.user.id, turma__ativa=True)
    return render(request, 'academico/professor/inicio.html', {'alocacoes': alocacoes})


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
def listar_turmas(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    turmas = Turma.objects.all()
    return render(
        request,
        'academico/coordenacao/listar_turmas.html',
        {'turmas': turmas},
    )


@login_required(login_url='usuarios:login')
def cadastrar_turma(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    if request.POST:
        form = TurmaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Turma cadastrada com sucesso.')
            return redirect('academico:listar_turmas')
        messages.error(request, 'Erro no formulário.')
    else:
        form = TurmaForm()
    return render(request, 'academico/coordenacao/form_turma.html', {'form': form})


@login_required(login_url='usuarios:login')
def alterar_turma(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    turma = Turma.objects.get(pk=id)
    if request.POST:
        form = TurmaForm(request.POST, instance=turma)
        if form.is_valid():
            form.save()
            messages.success(request, 'Turma alterada com sucesso.')
            return redirect('academico:listar_turmas')
        messages.error(request, 'Erro no preenchimento do formulário.')
    else:
        form = TurmaForm(instance=turma)
    return render(
        request,
        'academico/coordenacao/form_turma.html',
        {'form': form, 'editar': True},
    )


@login_required(login_url='usuarios:login')
def inativar_turma(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    turma = Turma.objects.get(pk=id)

    if not turma.ativa:
        messages.error(request, 'Esta turma já está inativa.')
        return redirect('academico:listar_turmas')

    if request.POST:
        turma.ativa = False
        turma.save()
        messages.success(request, 'Turma inativada com sucesso.')
        return redirect('academico:listar_turmas')
    return render(
        request,
        'academico/coordenacao/inativar_turma.html',
        {'turma': turma},
    )


@login_required(login_url='usuarios:login')
def reativar_turma(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    turma = Turma.objects.get(pk=id)

    if turma.ativa:
        messages.error(request, 'Esta turma já está ativa.')
        return redirect('academico:listar_turmas')

    if request.POST:
        turma.ativa = True
        turma.save()
        messages.success(request, 'Turma reativada com sucesso.')
        return redirect('academico:listar_turmas')
    return render(
        request,
        'academico/coordenacao/reativar_turma.html',
        {'turma': turma},
    )


@login_required(login_url='usuarios:login')
def coordenacao_alocacoes_relatorios(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)

    tipo = request.GET.get('tipo', 'PROFESSOR')
    if tipo not in ('PROFESSOR', 'ALUNO'):
        tipo = 'PROFESSOR'
    turma_id = request.GET.get('turma', '')
    turmas = Turma.objects.all()
    registros = []

    if tipo == 'ALUNO':
        matriculas = Matricula.objects.select_related('aluno', 'turma')
        if turma_id:
            matriculas = matriculas.filter(turma_id=turma_id)
        for mat in matriculas:
            registros.append({
                'nome': mat.aluno.nome,
                'perfil': 'Aluno',
                'turma': str(mat.turma),
                'disciplina': 'Todas as disciplinas da turma',
                'ativo': mat.turma.ativa and mat.aluno.is_active,
            })
    else:
        alocacoes = TurmaDisciplina.objects.select_related('turma', 'disciplina', 'professor')
        if turma_id:
            alocacoes = alocacoes.filter(turma_id=turma_id)
        for aloc in alocacoes:
            registros.append({
                'nome': aloc.professor.nome,
                'perfil': 'Professor',
                'turma': str(aloc.turma),
                'disciplina': aloc.disciplina.nome,
                'ativo': aloc.turma.ativa and aloc.professor.is_active,
            })

    return render(
        request,
        'academico/coordenacao/alocacoes_relatorios.html',
        {
            'tipo': tipo,
            'turma_id': turma_id,
            'turmas': turmas,
            'registros': registros,
        },
    )


@login_required(login_url='usuarios:login')
def coordenacao_relatorios(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)

    turma_id = request.GET.get('turma', '')
    disciplina_id = request.GET.get('disciplina', '')
    aluno_id = request.GET.get('aluno', '')
    situacao_filtro = request.GET.get('situacao', '')

    turmas = Turma.objects.all()
    if turma_id:
        disciplinas = Disciplina.objects.filter(turma_disciplinas__turma_id=turma_id).distinct()
    else:
        disciplinas = Disciplina.objects.all()

    matriculas = Matricula.objects.select_related('aluno', 'turma').prefetch_related(
        'notas',
        'frequencias',
        'turma__turma_disciplinas__disciplina',
    )
    if turma_id:
        matriculas = matriculas.filter(turma_id=turma_id)

    alunos_disponiveis = []
    ids_vistos = set()
    for mat in matriculas:
        if mat.aluno_id not in ids_vistos:
            ids_vistos.add(mat.aluno_id)
            alunos_disponiveis.append(mat.aluno)

    desempenho_alunos = []
    notas_parciais_turma = []
    notas_finais_turma = []
    medias_turma = []
    total_avaliados = 0
    total_aprovados = 0
    total_reprovados = 0

    for mat in matriculas:
        tds = list(mat.turma.turma_disciplinas.all())
        if disciplina_id:
            tds = [td for td in tds if str(td.disciplina_id) == str(disciplina_id)]

        medias_aluno = []
        frequencias_aluno = []
        for td in tds:
            notas_td = mat.notas.filter(turma_disciplina=td)
            for nota in notas_td:
                if nota.tipo == 'PARCIAL':
                    notas_parciais_turma.append(float(nota.valor))
                elif nota.tipo == 'FINAL':
                    notas_finais_turma.append(float(nota.valor))

            media = mat.calcular_media(td)
            freq = mat.calcular_frequencia(td)
            if media is not None:
                medias_aluno.append(float(media))
            if freq is not None:
                frequencias_aluno.append(float(freq))

        nota_final = round(sum(medias_aluno) / len(medias_aluno), 2) if medias_aluno else None
        frequencia = round(sum(frequencias_aluno) / len(frequencias_aluno), 1) if frequencias_aluno else None

        if nota_final is None:
            situacao_cod = 'em_andamento'
            situacao_label = 'Em andamento'
        elif nota_final >= 6 and (frequencia is None or frequencia >= 75):
            situacao_cod = 'aprovado'
            situacao_label = 'Aprovado'
            total_avaliados += 1
            total_aprovados += 1
            medias_turma.append(nota_final)
        else:
            situacao_cod = 'reprovado'
            situacao_label = 'Reprovado'
            total_avaliados += 1
            total_reprovados += 1
            medias_turma.append(nota_final)

        if aluno_id and str(mat.aluno_id) != str(aluno_id):
            continue
        if situacao_filtro and situacao_cod != situacao_filtro:
            continue

        desempenho_alunos.append({
            'aluno': mat.aluno.nome,
            'turma': str(mat.turma),
            'nota_final': nota_final,
            'frequencia': frequencia,
            'situacao_cod': situacao_cod,
            'situacao_label': situacao_label,
        })

    resumo_turma = {
        'media_parcial': round(sum(notas_parciais_turma) / len(notas_parciais_turma), 2) if notas_parciais_turma else None,
        'media_final': round(sum(notas_finais_turma) / len(notas_finais_turma), 2) if notas_finais_turma else None,
        'media_geral': round(sum(medias_turma) / len(medias_turma), 2) if medias_turma else None,
        'pct_aprovados': round(total_aprovados * 100 / total_avaliados, 1) if total_avaliados else None,
        'pct_reprovados': round(total_reprovados * 100 / total_avaliados, 1) if total_avaliados else None,
    }

    return render(
        request,
        'academico/coordenacao/relatorios.html',
        {
            'turmas': turmas,
            'disciplinas': disciplinas,
            'alunos_disponiveis': alunos_disponiveis,
            'turma_id': turma_id,
            'disciplina_id': disciplina_id,
            'aluno_id': aluno_id,
            'situacao_filtro': situacao_filtro,
            'desempenho_alunos': desempenho_alunos,
            'resumo_turma': resumo_turma,
        },
    )

@login_required(login_url='usuarios:login')
def alocar_professor(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    if request.POST:
        form = TurmaDisciplinaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Professor alocado com sucesso.")
            return redirect('academico:alocar_professor')
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = TurmaDisciplinaForm()
    alocacoes = TurmaDisciplina.objects.all()
    return render(
        request,
        'academico/coordenacao/alocar_professor.html',
        {'form': form, 'alocacoes': alocacoes},
    )

@login_required(login_url='usuarios:login')
def cadastrar_horario(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    alocacao = TurmaDisciplina.objects.get(pk=id)
    if request.POST:
        form = HorarioAulaForm(request.POST, instance=HorarioAula(turma_disciplina=alocacao))
        if form.is_valid():
            form.save()
            messages.success(request, "Horário cadastrado com sucesso.")
            return redirect('academico:cadastrar_horario', id=alocacao.id)
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = HorarioAulaForm()
    horarios = alocacao.horarios.all()
    return render(
        request,
        'academico/coordenacao/cadastrar_horario.html',
        {'alocacao': alocacao, 'form': form, 'horarios': horarios},
    )


@login_required(login_url='usuarios:login')
def excluir_alocacao(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    alocacao = TurmaDisciplina.objects.get(pk=id)

    if alocacao.notas.exists() or alocacao.frequencia.exists():
        messages.error(
            request,
            'Esta alocação já tem notas ou frequências lançadas e não pode ser excluída.',
        )
        return redirect('academico:alocar_professor')

    if request.POST:
        alocacao.delete()
        messages.success(request, 'Alocação excluída com sucesso.')
        return redirect('academico:alocar_professor')
    return render(
        request,
        'academico/coordenacao/excluir_alocacao.html',
        {'alocacao': alocacao},
    )

    
@login_required(login_url='usuarios:login')
def matricular_aluno(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    if request.POST:
        form = MatriculaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Aluno matriculado com sucesso.")
            return redirect('academico:matricular_aluno')
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = MatriculaForm()
    matriculas = Matricula.objects.all()
    return render(
        request,
        'academico/coordenacao/matricular_aluno.html',
        {'form': form, 'matriculas': matriculas},
    )