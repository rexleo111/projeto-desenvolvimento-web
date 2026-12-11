from datetime import date, time
from decimal import Decimal
from django.core.management.base import BaseCommand

from academico.models import Disciplina, HorarioAula, Matricula, Turma, TurmaDisciplina
from avaliacoes.models import Frequencia, Nota, ObservacaoPedagogica
from usuarios.models import Aluno, Coordenador, Endereco, Professor


class Command(BaseCommand):
    help = 'Carrega dados iniciais de demonstração de forma idempotente.'

    def handle(self, *args, **options):
        gestor, _ = Coordenador.objects.get_or_create(
            username='gestor',
            defaults={
                'email': 'gestor@colegionovomundo.edu.br',
                'nome': 'Ana Paula Ribeiro',
                'perfil': 'COORDENADOR',
                'is_staff': True,
                'is_superuser': True,
            },
        )
        if not gestor.has_usable_password():
            gestor.set_password('escola2026')
            gestor.save()

        professor, _ = Professor.objects.get_or_create(
            username='professor',
            defaults={
                'email': 'professor@colegionovomundo.edu.br',
                'nome': 'Carlos Eduardo Mendes',
                'perfil': 'PROFESSOR',
            },
        )
        if not professor.has_usable_password():
            professor.set_password('escola2026')
            professor.save()

        aluno1, _ = Aluno.objects.get_or_create(
            username='aluno',
            defaults={
                'email': 'aluno@colegionovomundo.edu.br',
                'nome': 'Lucas Henrique Almeida',
                'perfil': 'ALUNO',
            },
        )
        if not aluno1.has_usable_password():
            aluno1.set_password('escola2026')
            aluno1.save()

        aluno2, _ = Aluno.objects.get_or_create(
            username='aluno2',
            defaults={
                'email': 'mariana@colegionovomundo.edu.br',
                'nome': 'Mariana Costa Silva',
                'perfil': 'ALUNO',
            },
        )
        if not aluno2.has_usable_password():
            aluno2.set_password('escola2026')
            aluno2.save()

        aluno3, _ = Aluno.objects.get_or_create(
            username='aluno3',
            defaults={
                'email': 'pedro@colegionovomundo.edu.br',
                'nome': 'Pedro Augusto Lima',
                'perfil': 'ALUNO',
            },
        )
        if not aluno3.has_usable_password():
            aluno3.set_password('escola2026')
            aluno3.save()

        for usuario, numero in [
            (gestor, '100'),
            (professor, '204'),
            (aluno1, '302'),
            (aluno2, '415'),
            (aluno3, '508'),
        ]:
            Endereco.objects.get_or_create(
                usuario=usuario,
                defaults={
                    'cep': '70740-620',
                    'logradouro': 'SQN 206 Bloco B',
                    'numero': numero,
                    'bairro': 'Asa Norte',
                    'cidade': 'Brasília',
                    'estado': 'DF',
                },
            )

        matematica, _ = Disciplina.objects.get_or_create(nome='Matemática')
        portugues, _ = Disciplina.objects.get_or_create(nome='Português')
        historia, _ = Disciplina.objects.get_or_create(nome='História')

        turma_3a, _ = Turma.objects.get_or_create(
            nome='3º Ano A',
            ano_letivo=2026,
            defaults={'ativa': True},
        )
        turma_2b, _ = Turma.objects.get_or_create(
            nome='2º Ano B',
            ano_letivo=2026,
            defaults={'ativa': True},
        )

        aloc_mat, _ = TurmaDisciplina.objects.get_or_create(
            turma=turma_3a,
            disciplina=matematica,
            defaults={'professor': professor},
        )
        aloc_hist, _ = TurmaDisciplina.objects.get_or_create(
            turma=turma_3a,
            disciplina=historia,
            defaults={'professor': professor},
        )
        aloc_port, _ = TurmaDisciplina.objects.get_or_create(
            turma=turma_2b,
            disciplina=portugues,
            defaults={'professor': professor},
        )

        for aloc, dia, inicio, fim in [
            (aloc_mat, 'SEGUNDA', time(8, 0), time(9, 40)),
            (aloc_mat, 'QUARTA', time(8, 0), time(9, 40)),
            (aloc_hist, 'SEXTA', time(10, 0), time(11, 40)),
            (aloc_port, 'TERCA', time(14, 0), time(15, 40)),
        ]:
            HorarioAula.objects.get_or_create(
                turma_disciplina=aloc,
                dia_semana=dia,
                hora_inicio=inicio,
                hora_fim=fim,
            )

        mat_aluno1, _ = Matricula.objects.get_or_create(aluno=aluno1, turma=turma_3a)
        mat_aluno2, _ = Matricula.objects.get_or_create(aluno=aluno2, turma=turma_3a)
        mat_aluno3, _ = Matricula.objects.get_or_create(aluno=aluno3, turma=turma_3a)

        for matricula, aloc, tipo, valor in [
            (mat_aluno1, aloc_mat, 'PARCIAL', Decimal('8.00')),
            (mat_aluno1, aloc_mat, 'FINAL', Decimal('9.00')),
            (mat_aluno1, aloc_hist, 'FINAL', Decimal('8.50')),
            (mat_aluno2, aloc_mat, 'PARCIAL', Decimal('7.00')),
            (mat_aluno2, aloc_mat, 'FINAL', Decimal('7.50')),
            (mat_aluno3, aloc_mat, 'PARCIAL', Decimal('4.50')),
            (mat_aluno3, aloc_mat, 'FINAL', Decimal('5.00')),
        ]:
            Nota.objects.get_or_create(
                matricula=matricula,
                turma_disciplina=aloc,
                tipo=tipo,
                defaults={'valor': valor},
            )

        for matricula, aloc, dia_chamada, presente in [
            (mat_aluno1, aloc_mat, date(2026, 3, 2), True),
            (mat_aluno1, aloc_mat, date(2026, 3, 4), True),
            (mat_aluno1, aloc_hist, date(2026, 3, 6), True),
            (mat_aluno2, aloc_mat, date(2026, 3, 2), True),
            (mat_aluno2, aloc_mat, date(2026, 3, 4), True),
            (mat_aluno3, aloc_mat, date(2026, 3, 2), True),
            (mat_aluno3, aloc_mat, date(2026, 3, 4), False),
        ]:
            Frequencia.objects.get_or_create(
                matricula=matricula,
                turma_disciplina=aloc,
                data=dia_chamada,
                defaults={'presente': presente},
            )

        ObservacaoPedagogica.objects.get_or_create(
            aluno=aluno1,
            professor=professor,
            texto='Excelente participação nas aulas e entrega pontual das atividades.',
            defaults={'data': date(2026, 3, 6)},
        )

        self.stdout.write(self.style.SUCCESS('Dados de demonstração carregados com sucesso.'))
