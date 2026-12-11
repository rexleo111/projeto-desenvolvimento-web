from datetime import date, time
from decimal import Decimal
from django.test import TestCase
from django.urls import reverse

from avaliacoes.models import Frequencia, Nota, ObservacaoPedagogica
from usuarios.models import Aluno, Coordenador, Professor
from .models import Disciplina, HorarioAula, Matricula, Turma, TurmaDisciplina


class AcademicoFluxoTests(TestCase):
    def setUp(self):
        self.coordenador = Coordenador.objects.create_user(
            username='coord_acad',
            email='coord_acad@colegio.com',
            password='senha123',
            nome='Coordenador Acadêmico',
            perfil='COORDENADOR',
        )
        self.professor = Professor.objects.create_user(
            username='prof_acad',
            email='prof_acad@colegio.com',
            password='senha123',
            nome='Professor Acadêmico',
            perfil='PROFESSOR',
        )
        self.aluno = Aluno.objects.create_user(
            username='aluno_acad',
            email='aluno_acad@colegio.com',
            password='senha123',
            nome='Aluno Acadêmico',
            perfil='ALUNO',
        )
        self.disciplina = Disciplina.objects.create(nome='Matemática')
        self.turma = Turma.objects.create(nome='1º Ano A', ano_letivo=2026, ativa=True)

    def test_crud_disciplina_e_turma(self):
        self.client.login(username='coord_acad', password='senha123')

        r_disc = self.client.post(
            reverse('academico:cadastrar_disciplina'),
            {'nome': 'História'},
        )
        self.assertRedirects(r_disc, reverse('academico:listar_disciplinas'))
        self.assertTrue(Disciplina.objects.filter(nome='História').exists())

        r_inativar = self.client.post(
            reverse('academico:inativar_turma', args=[self.turma.id]),
            {'confirmar': '1'},
        )
        self.assertRedirects(r_inativar, reverse('academico:listar_turmas'))
        self.turma.refresh_from_db()
        self.assertFalse(self.turma.ativa)

        r_reativar = self.client.post(
            reverse('academico:reativar_turma', args=[self.turma.id]),
            {'confirmar': '1'},
        )
        self.assertRedirects(r_reativar, reverse('academico:listar_turmas'))
        self.turma.refresh_from_db()
        self.assertTrue(self.turma.ativa)

    def test_alocar_professor_e_cadastrar_horario(self):
        self.client.login(username='coord_acad', password='senha123')

        r_aloc = self.client.post(
            reverse('academico:alocar_professor'),
            {
                'turma': self.turma.id,
                'disciplina': self.disciplina.id,
                'professor': self.professor.id,
            },
        )
        self.assertRedirects(r_aloc, reverse('academico:alocar_professor'))
        alocacao = TurmaDisciplina.objects.get(turma=self.turma, disciplina=self.disciplina)

        r_hor = self.client.post(
            reverse('academico:cadastrar_horario', args=[alocacao.id]),
            {
                'dia_semana': 'SEGUNDA',
                'hora_inicio': '08:00',
                'hora_fim': '09:40',
            },
        )
        self.assertRedirects(r_hor, reverse('academico:cadastrar_horario', args=[alocacao.id]))
        self.assertEqual(HorarioAula.objects.filter(turma_disciplina=alocacao).count(), 1)

    def test_matricular_aluno_e_bloquear_duplicidade(self):
        self.client.login(username='coord_acad', password='senha123')
        url = reverse('academico:matricular_aluno')

        r_ok = self.client.post(url, {'turma': self.turma.id, 'aluno': self.aluno.id})
        self.assertRedirects(r_ok, url)
        self.assertEqual(Matricula.objects.filter(turma=self.turma, aluno=self.aluno).count(), 1)

        r_dup = self.client.post(url, {'turma': self.turma.id, 'aluno': self.aluno.id})
        self.assertEqual(r_dup.status_code, 200)
        self.assertContains(r_dup, 'Este aluno já está matriculado nesta turma.')

    def test_portal_aluno_exibe_disciplinas_e_boletim(self):
        alocacao = TurmaDisciplina.objects.create(
            turma=self.turma,
            disciplina=self.disciplina,
            professor=self.professor,
        )
        HorarioAula.objects.create(
            turma_disciplina=alocacao,
            dia_semana='TERCA',
            hora_inicio=time(10, 0),
            hora_fim=time(11, 40),
        )
        matricula = Matricula.objects.create(aluno=self.aluno, turma=self.turma)
        Nota.objects.create(
            matricula=matricula,
            turma_disciplina=alocacao,
            tipo='FINAL',
            valor=Decimal('8.50'),
        )
        Frequencia.objects.create(
            matricula=matricula,
            turma_disciplina=alocacao,
            data=date(2026, 3, 10),
            presente=True,
        )
        ObservacaoPedagogica.objects.create(
            aluno=self.aluno,
            professor=self.professor,
            texto='Bom desempenho nas atividades.',
        )

        self.client.login(username='aluno_acad', password='senha123')

        r_ini = self.client.get(reverse('academico:aluno_inicio'))
        self.assertEqual(r_ini.status_code, 200)
        self.assertContains(r_ini, 'Matemática')
        self.assertContains(r_ini, 'Terça-feira')

        r_notas = self.client.get(reverse('academico:aluno_notas'))
        self.assertEqual(r_notas.status_code, 200)
        self.assertContains(r_notas, 'Aprovado')

        r_cont = self.client.get(reverse('academico:aluno_conteudo'))
        self.assertEqual(r_cont.status_code, 200)
        self.assertContains(r_cont, 'Bom desempenho nas atividades.')

    def test_relatorios_gestor_exibem_rendimento_e_alocacoes(self):
        alocacao = TurmaDisciplina.objects.create(
            turma=self.turma,
            disciplina=self.disciplina,
            professor=self.professor,
        )
        matricula = Matricula.objects.create(aluno=self.aluno, turma=self.turma)
        Nota.objects.create(
            matricula=matricula,
            turma_disciplina=alocacao,
            tipo='FINAL',
            valor=Decimal('7.50'),
        )
        Frequencia.objects.create(
            matricula=matricula,
            turma_disciplina=alocacao,
            data=date(2026, 3, 12),
            presente=True,
        )

        self.client.login(username='coord_acad', password='senha123')

        r_rend = self.client.get(
            f"{reverse('academico:coordenacao_relatorios')}?turma={self.turma.id}"
        )
        self.assertEqual(r_rend.status_code, 200)
        self.assertContains(r_rend, 'Aluno Acadêmico')
        self.assertContains(r_rend, 'Aprovado')

        r_aloc = self.client.get(
            f"{reverse('academico:coordenacao_alocacoes_relatorios')}?tipo=PROFESSOR&turma={self.turma.id}"
        )
        self.assertEqual(r_aloc.status_code, 200)
        self.assertContains(r_aloc, 'Professor Acadêmico')
        self.assertContains(r_aloc, 'Matemática')

    def test_excluir_alocacao_sem_lancamentos(self):
        alocacao = TurmaDisciplina.objects.create(
            turma=self.turma,
            disciplina=self.disciplina,
            professor=self.professor,
        )
        self.client.login(username='coord_acad', password='senha123')

        resposta = self.client.post(
            reverse('academico:excluir_alocacao', args=[alocacao.id]),
            {'confirmar': '1'},
        )
        self.assertRedirects(resposta, reverse('academico:alocar_professor'))
        self.assertFalse(TurmaDisciplina.objects.filter(pk=alocacao.id).exists())

    def test_bloquear_exclusao_alocacao_com_lancamentos(self):
        alocacao = TurmaDisciplina.objects.create(
            turma=self.turma,
            disciplina=self.disciplina,
            professor=self.professor,
        )
        matricula = Matricula.objects.create(aluno=self.aluno, turma=self.turma)
        Nota.objects.create(
            matricula=matricula,
            turma_disciplina=alocacao,
            tipo='FINAL',
            valor=Decimal('8.00'),
        )
        self.client.login(username='coord_acad', password='senha123')

        resposta = self.client.post(
            reverse('academico:excluir_alocacao', args=[alocacao.id]),
            {'confirmar': '1'},
        )
        self.assertRedirects(resposta, reverse('academico:alocar_professor'))
        self.assertTrue(TurmaDisciplina.objects.filter(pk=alocacao.id).exists())

