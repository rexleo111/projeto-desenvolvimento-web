from django.test import TestCase
from django.urls import reverse

from .models import Aluno, Coordenador, Endereco, Usuario


class UsuariosFluxoTests(TestCase):
    def setUp(self):
        self.coordenador = Coordenador.objects.create_user(
            username='coord_teste',
            email='coord@colegio.com',
            password='senha123',
            nome='Coordenador Teste',
            perfil='COORDENADOR',
        )
        self.aluno = Aluno.objects.create_user(
            username='aluno_teste',
            email='aluno@colegio.com',
            password='senha123',
            nome='Aluno Teste',
            perfil='ALUNO',
        )

    def test_login_redireciona_para_portal_do_perfil(self):
        resposta = self.client.post(
            reverse('usuarios:login'),
            {'usuario': 'aluno_teste', 'senha': 'senha123'},
        )
        self.assertRedirects(resposta, reverse('academico:aluno_inicio'))

    def test_bloqueia_acesso_de_outro_perfil(self):
        self.client.login(username='aluno_teste', password='senha123')
        resposta = self.client.get(reverse('usuarios:listar_usuarios'))
        self.assertRedirects(resposta, reverse('academico:aluno_inicio'))

    def test_cadastrar_usuario_com_endereco(self):
        self.client.login(username='coord_teste', password='senha123')
        resposta = self.client.post(
            reverse('usuarios:cadastrar_usuario', args=['ALUNO']),
            {
                'nome': 'Maria Silva',
                'username': 'maria_silva',
                'email': 'maria@colegio.com',
                'senha': 'senha123',
                'confirmar_senha': 'senha123',
                'cep': '70740620',
                'logradouro': 'SQN 206',
                'numero': '12',
                'bairro': 'Asa Norte',
                'cidade': 'Brasília',
                'estado': 'df',
            },
        )
        self.assertRedirects(resposta, reverse('usuarios:listar_usuarios'))
        novo_usuario = Usuario.objects.get(username='maria_silva')
        endereco = Endereco.objects.get(usuario=novo_usuario)
        self.assertEqual(endereco.cep, '70740-620')
        self.assertEqual(endereco.estado, 'DF')

    def test_inativar_e_reativar_usuario(self):
        self.client.login(username='coord_teste', password='senha123')

        r_inativar = self.client.post(
            reverse('usuarios:inativar_usuario', args=[self.aluno.id]),
            {'confirmar': '1'},
        )
        self.assertRedirects(r_inativar, reverse('usuarios:listar_usuarios'))
        self.aluno.refresh_from_db()
        self.assertFalse(self.aluno.is_active)

        r_reativar = self.client.post(
            reverse('usuarios:reativar_usuario', args=[self.aluno.id]),
            {'confirmar': '1'},
        )
        self.assertRedirects(r_reativar, reverse('usuarios:listar_usuarios'))
        self.aluno.refresh_from_db()
        self.assertTrue(self.aluno.is_active)
