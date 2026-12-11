import os
from io import StringIO
from unittest.mock import patch
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase
from django.utils.crypto import get_random_string

from avaliacoes.models import Nota
from usuarios.models import Usuario


class DadosDemoCommandTests(TestCase):
    def test_comando_exige_senha_por_ambiente_ou_parametro(self):
        with patch.dict(os.environ, {}, clear=False):
            os.environ.pop('DJANGO_DEMO_PASSWORD', None)
            with self.assertRaises(CommandError):
                call_command('carregar_dados_demo', stdout=StringIO())

    def test_comando_carregar_dados_demo_idempotente(self):
        senha_demo = get_random_string(12)
        with patch.dict(os.environ, {'DJANGO_DEMO_PASSWORD': senha_demo}):
            call_command('carregar_dados_demo', stdout=StringIO())
            total_usuarios_1 = Usuario.objects.count()
            total_notas_1 = Nota.objects.count()

            call_command('carregar_dados_demo', stdout=StringIO())

        self.assertEqual(Usuario.objects.count(), total_usuarios_1)
        self.assertEqual(Nota.objects.count(), total_notas_1)
        for username in ('gestor', 'professor', 'aluno', 'aluno2', 'aluno3'):
            self.assertTrue(Usuario.objects.filter(username=username).exists())
            self.assertTrue(self.client.login(username=username, password=senha_demo))
            self.client.logout()

    def test_hash_sessao_consistente_entre_instancias(self):
        senha_demo = get_random_string(12)
        with patch.dict(os.environ, {'DJANGO_DEMO_PASSWORD': senha_demo}):
            call_command('carregar_dados_demo', stdout=StringIO())
            gestor_1 = Usuario.objects.get(username='gestor')
            prof_1 = Usuario.objects.get(username='professor')
            hash_gestor_1 = gestor_1.get_session_auth_hash()
            salt_gestor = gestor_1.password.split('$')[2]
            salt_prof = prof_1.password.split('$')[2]

            # Simula novo cold start limpando o banco e recarregando os dados demo
            gestor_1.password = ''
            gestor_1.save()
            call_command('carregar_dados_demo', stdout=StringIO())
            gestor_2 = Usuario.objects.get(username='gestor')

        self.assertEqual(hash_gestor_1, gestor_2.get_session_auth_hash())
        self.assertNotEqual(salt_gestor, salt_prof)
