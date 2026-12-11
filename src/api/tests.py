from decimal import Decimal
from django.test import TestCase
from rest_framework.test import APIClient
from academico.models import Disciplina, Matricula, Turma, TurmaDisciplina
from avaliacoes.models import Frequencia, Nota
from usuarios.models import Aluno, Coordenador, Professor


class ApiRestTests(TestCase):
    def setUp(self):
        self.client = APIClient()

        self.coordenador = Coordenador.objects.create_user(
            username='coord1',
            email='coord1@colegio.com',
            password='senha123',
            nome='Coordenador Teste',
            perfil='COORDENADOR',
        )
        self.professor = Professor.objects.create_user(
            username='prof1',
            email='prof1@colegio.com',
            password='senha123',
            nome='Professor Teste',
            perfil='PROFESSOR',
        )
        self.aluno = Aluno.objects.create_user(
            username='aluno1',
            email='aluno1@colegio.com',
            password='senha123',
            nome='Aluno Teste',
            perfil='ALUNO',
        )

        self.disciplina = Disciplina.objects.create(nome='Matemática')
        self.turma = Turma.objects.create(nome='1º Ano A', ano_letivo=2026, ativa=True)
        self.turma_disciplina = TurmaDisciplina.objects.create(
            turma=self.turma,
            disciplina=self.disciplina,
            professor=self.professor,
        )
        self.matricula = Matricula.objects.create(aluno=self.aluno, turma=self.turma)

        Nota.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            tipo='PARCIAL',
            valor=Decimal('8.00'),
        )
        Nota.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            tipo='FINAL',
            valor=Decimal('9.00'),
        )
        Frequencia.objects.create(
            matricula=self.matricula,
            turma_disciplina=self.turma_disciplina,
            presente=True,
        )

    def obter_token(self, username, password):
        resposta = self.client.post(
            '/api/auth/token/',
            {'username': username, 'password': password},
            format='json',
        )
        return resposta.data['token']

    def test_gerar_token_valido(self):
        resposta = self.client.post(
            '/api/auth/token/',
            {'username': 'aluno1', 'password': 'senha123'},
            format='json',
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertIn('token', resposta.data)

    def test_bloquear_requisicao_sem_token(self):
        self.assertEqual(self.client.get('/api/turmas/').status_code, 401)
        self.assertEqual(self.client.get('/api/boletim/').status_code, 401)

    def test_permissoes_por_perfil(self):
        token_aluno = self.obter_token('aluno1', 'senha123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token_aluno}')
        self.assertEqual(self.client.get('/api/turmas/').status_code, 403)

        token_prof = self.obter_token('prof1', 'senha123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token_prof}')
        self.assertEqual(self.client.get('/api/boletim/').status_code, 403)

        token_coord = self.obter_token('coord1', 'senha123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token_coord}')
        resposta_turmas = self.client.get('/api/turmas/')
        self.assertEqual(resposta_turmas.status_code, 200)
        self.assertEqual(resposta_turmas.data['count'], 1)

    def test_boletim_retorna_notas_media_e_frequencia(self):
        token_aluno = self.obter_token('aluno1', 'senha123')
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token_aluno}')

        resposta = self.client.get('/api/boletim/')
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(resposta.data['count'], 1)

        disciplina = resposta.data['results'][0]['disciplinas'][0]
        self.assertEqual(disciplina['disciplina'], 'Matemática')
        self.assertEqual(disciplina['media'], 8.5)
        self.assertEqual(disciplina['frequencia'], 100.0)

    def test_documentacao_swagger_redoc_e_schema_disponiveis(self):
        r_schema = self.client.get('/api/schema/')
        self.assertEqual(r_schema.status_code, 200)
        self.assertContains(r_schema, 'API do Colégio Novo Mundo')
        self.assertEqual(self.client.get('/api/docs/swagger/').status_code, 200)
        self.assertEqual(self.client.get('/api/docs/redoc/').status_code, 200)