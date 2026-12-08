from django.contrib.auth.models import AbstractUser
from django.db import models

PERFIS = [
    ('ALUNO', 'Aluno'),
    ('PROFESSOR', 'Professor'),
    ('COORDENADOR', 'Coordenador'),
]


class Usuario(AbstractUser):

    first_name = None
    last_name = None

    nome = models.CharField(max_length=150, null=False)
    email = models.EmailField(unique=True, null=False)
    perfil = models.CharField(max_length=20, choices=PERFIS, null=False)

    class Meta:
        db_table = 'usuario'
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Aluno(Usuario):
    class Meta:
        db_table = 'aluno'


class Professor(Usuario):
    class Meta:
        db_table = 'professor'
        verbose_name_plural = 'Professores'


class Coordenador(Usuario):
    class Meta:
        db_table = 'coordenador'
        verbose_name_plural = 'Coordenadores'


class Endereco(models.Model):
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, related_name='endereco')
    cep = models.CharField(max_length=9, null=False)
    logradouro = models.CharField(max_length=255, null=False)
    numero = models.CharField(max_length=10, null=False)
    bairro = models.CharField(max_length=100, null=False)
    cidade = models.CharField(max_length=100, null=False)
    estado = models.CharField(max_length=2, null=False)

    class Meta:
        db_table = 'endereco'

    def __str__(self):
        return f'{self.logradouro}, {self.numero} - {self.cidade}/{self.estado}'