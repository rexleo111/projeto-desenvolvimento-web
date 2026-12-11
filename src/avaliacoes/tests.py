from datetime import date
from decimal import Decimal
from django.test import TestCase
from django.urls import reverse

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

    def test_fluxo_professor_notas_frequencia_observacao_e_relatorio(self):
        self.client.login(username='prof_aval', password='senha123')

        url_notas = reverse('avaliacoes:lancar_nota', args=[self.turma_disciplina.id])
        r_nota = self.client.post(
            url_notas,
            {'matricula': self.matricula.id, 'tipo': 'FINAL', 'valor': '8.5'},
        )
        self.assertRedirects(r_nota, url_notas)
        nota = Nota.objects.get(matricula=self.matricula, turma_disciplina=self.turma_disciplina)

        r_alterar = self.client.post(
            reverse('avaliacoes:alterar_nota', args=[nota.id]),
            {'matricula': self.matricula.id, 'tipo': 'FINAL', 'valor': '9.0'},
        )
        self.assertRedirects(r_alterar, url_notas)
        nota.refresh_from_db()
        self.assertEqual(nota.valor, Decimal('9.00'))

        url_freq = reverse('avaliacoes:lancar_frequencia', args=[self.turma_disciplina.id])
        r_freq = self.client.post(
            url_freq,
            {'matricula': self.matricula.id, 'data': '2026-04-02', 'presente': 'True'},
        )
        self.assertRedirects(r_freq, url_freq)
        self.assertEqual(Frequencia.objects.filter(matricula=self.matricula).count(), 1)

        r_obs = self.client.post(
            reverse('avaliacoes:registrar_observacao', args=[self.turma_disciplina.id]),
            {'aluno': self.aluno.id, 'texto': 'Ótima evolução no bimestre.'},
        )
        self.assertRedirects(r_obs, url_notas)
        self.assertTrue(
            ObservacaoPedagogica.objects.filter(
                aluno=self.aluno,
                texto='Ótima evolução no bimestre.',
            ).exists()
        )

        r_rel = self.client.get(reverse('avaliacoes:relatorio_turma', args=[self.turma_disciplina.id]))
        self.assertEqual(r_rel.status_code, 200)
        self.assertContains(r_rel, 'Aluno Avaliações')
        self.assertContains(r_rel, 'Aprovado')

    def test_relatorio_turma_regra_situacao(self):
        self.client.login(username='prof_aval', password='senha123')
        url_rel = reverse('avaliacoes:relatorio_turma', args=[self.turma_disciplina.id])

        r_andamento = self.client.get(url_rel)
        self.assertEqual(r_andamento.status_code, 200)
        self.assertContains(r_andamento, 'Em andamento')

        Nota.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            tipo='FINAL',
            valor=Decimal('8.00'),
        )
        Frequencia.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            data=date(2026, 4, 1),
            presente=True,
        )
        Frequencia.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            data=date(2026, 4, 2),
            presente=False,
        )

        r_reprovado = self.client.get(url_rel)
        self.assertEqual(r_reprovado.status_code, 200)
        self.assertContains(r_reprovado, 'Reprovado')

    def test_bloqueia_professor_de_outra_turma(self):
        Professor.objects.create_user(
            username='outro_prof',
            email='outro_prof@colegio.com',
            password='senha123',
            nome='Outro Professor',
            perfil='PROFESSOR',
        )
        self.client.login(username='outro_prof', password='senha123')

        resposta = self.client.get(reverse('avaliacoes:lancar_nota', args=[self.turma_disciplina.id]))
        self.assertRedirects(resposta, reverse('academico:professor_inicio'))

