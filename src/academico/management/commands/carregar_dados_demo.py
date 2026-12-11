import hashlib
import os
from datetime import date, time
from decimal import Decimal
from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.core.management.base import BaseCommand, CommandError

from academico.models import Disciplina, HorarioAula, Matricula, Turma, TurmaDisciplina
from avaliacoes.models import Frequencia, Nota, ObservacaoPedagogica
from usuarios.models import Aluno, Coordenador, Endereco, Professor


def _salt_demo_deterministico(username):
    """Gera salt estável por usuário para preservar o session auth hash entre instâncias."""
    base = f'{settings.SECRET_KEY}:{username}'.encode('utf-8')
    return hashlib.sha256(base).hexdigest()[:22]


def _garantir_usuario_demo(modelo, username, email, nome, perfil, senha, **extras):
    """Cria ou recupera um usuário demo garantindo senha utilizável."""
    usuario, criado = modelo.objects.get_or_create(
        username=username,
        defaults={
            'email': email,
            'nome': nome,
            'perfil': perfil,
            **extras,
        },
    )
    if criado or not usuario.password or not usuario.has_usable_password():
        usuario.password = make_password(senha, salt=_salt_demo_deterministico(username))
        usuario.save()
    return usuario


class Command(BaseCommand):
    help = 'Carrega dados iniciais de demonstração de forma idempotente.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--senha',
            help='Senha inicial das contas demo (ou use DJANGO_DEMO_PASSWORD).',
        )

    def handle(self, *args, **options):
        senha = options.get('senha') or os.environ.get('DJANGO_DEMO_PASSWORD')
        if not senha:
            raise CommandError(
                'Defina a variável de ambiente DJANGO_DEMO_PASSWORD ou informe --senha.'
            )

        gestor = _garantir_usuario_demo(
            Coordenador,
            username='gestor',
            email='gestor@colegionovomundo.edu.br',
            nome='Ana Paula Ribeiro',
            perfil='COORDENADOR',
            senha=senha,
            is_staff=True,
            is_superuser=True,
        )
        professor = _garantir_usuario_demo(
            Professor,
            username='professor',
            email='professor@colegionovomundo.edu.br',
            nome='Carlos Eduardo Mendes',
            perfil='PROFESSOR',
            senha=senha,
        )
        aluno1 = _garantir_usuario_demo(
            Aluno,
            username='aluno',
            email='aluno@colegionovomundo.edu.br',
            nome='Lucas Henrique Almeida',
            perfil='ALUNO',
            senha=senha,
        )
        aluno2 = _garantir_usuario_demo(
            Aluno,
            username='aluno2',
            email='mariana@colegionovomundo.edu.br',
            nome='Mariana Costa Silva',
            perfil='ALUNO',
            senha=senha,
        )
        aluno3 = _garantir_usuario_demo(
            Aluno,
            username='aluno3',
            email='pedro@colegionovomundo.edu.br',
            nome='Pedro Augusto Lima',
            perfil='ALUNO',
            senha=senha,
        )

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
