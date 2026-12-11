from io import StringIO
from django.core.management import call_command
from django.test import TestCase

from avaliacoes.models import Nota
from usuarios.models import Usuario


class DadosDemoCommandTests(TestCase):
    def test_comando_carregar_dados_demo_idempotente(self):
        call_command('carregar_dados_demo', stdout=StringIO())
        total_usuarios_1 = Usuario.objects.count()
        total_notas_1 = Nota.objects.count()

        call_command('carregar_dados_demo', stdout=StringIO())
        self.assertEqual(Usuario.objects.count(), total_usuarios_1)
        self.assertEqual(Nota.objects.count(), total_notas_1)
        self.assertTrue(Usuario.objects.filter(username='gestor').exists())
        self.assertTrue(Usuario.objects.filter(username='professor').exists())
        self.assertTrue(Usuario.objects.filter(username='aluno').exists())
