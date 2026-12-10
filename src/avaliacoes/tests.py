from datetime import date
from decimal import Decimal
from django.test import TestCase

from academico.models import Disciplina, Matricula, Turma, TurmaDisciplina
from usuarios.models import Aluno, Professor
from .models import Frequencia, Nota, ObservacaoPedagogica


class AvaliacoesCalculosTests(TestCase):
    def setUp(self):
        self.professor = Professor.objects.create_user(
            username='prof_aval',
            email='prof_aval@colegio.com',
            password='senha123',
            nome='Professor Avaliações',
            perfil='PROFESSOR',
        )
        self.aluno = Aluno.objects.create_user(
            username='aluno_aval',
            email='aluno_aval@colegio.com',
            password='senha123',
            nome='Aluno Avaliações',
            perfil='ALUNO',
        )
        self.disciplina = Disciplina.objects.create(nome='Física')
        self.turma = Turma.objects.create(nome='2º Ano A', ano_letivo=2026, ativa=True)
        self.turma_disciplina = TurmaDisciplina.objects.create(
            turma=self.turma,
            disciplina=self.disciplina,
            professor=self.professor,
        )
        self.matricula = Matricula.objects.create(aluno=self.aluno, turma=self.turma)

    def test_calcular_media_notas(self):
        self.assertIsNone(self.matricula.calcular_media(self.turma_disciplina))

        Nota.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            tipo='PARCIAL',
            valor=Decimal('7.00'),
        )
        Nota.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            tipo='FINAL',
            valor=Decimal('9.00'),
        )
        self.assertEqual(self.matricula.calcular_media(self.turma_disciplina), Decimal('8.00'))

    def test_calcular_frequencia_presencas(self):
        self.assertIsNone(self.matricula.calcular_frequencia(self.turma_disciplina))

        Frequencia.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            data=date(2026, 4, 1),
            presente=True,
        )
        Frequencia.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            data=date(2026, 4, 8),
            presente=False,
        )
        self.assertEqual(self.matricula.calcular_frequencia(self.turma_disciplina), 50.0)

    def test_registrar_observacao_pedagogica(self):
        obs = ObservacaoPedagogica.objects.create(
            aluno=self.aluno,
            professor=self.professor,
            texto='Participação ativa na aula prática.',
        )
        self.assertEqual(self.aluno.observacoes.count(), 1)
        self.assertEqual(obs.professor, self.professor)
