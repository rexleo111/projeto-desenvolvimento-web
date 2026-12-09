from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone
from usuarios.models import Aluno, Professor

# Create your models here.

DIAS_SEMANA = [
    ('SEGUNDA', 'Segunda-feira'),
    ('TERCA', 'Terça-feira'),
    ('QUARTA', 'Quarta-feira'),
    ('QUINTA', 'Quinta-feira'),
    ('SEXTA', 'Sexta-feira'),
]


class Disciplina(models.Model):
    nome = models.CharField(max_length=100, null=False, unique=True)

    class Meta:
        db_table = 'disciplina'
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Turma(models.Model):
    nome = models.CharField(max_length=50, null=False)
    ano_letivo = models.PositiveIntegerField(null=False)
    ativa = models.BooleanField(default=True)

    class Meta:
        db_table = 'turma'
        ordering = ['-ano_letivo', 'nome']
        constraints = [
            models.UniqueConstraint(fields=['nome', 'ano_letivo'], name='turma_unica_por_ano'),
        ]

    def __str__(self):
        return f'{self.nome} ({self.ano_letivo})'


class TurmaDisciplina(models.Model):
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE, related_name='turma_disciplinas')
    disciplina = models.ForeignKey(Disciplina, on_delete=models.PROTECT, related_name='turma_disciplinas')
    professor = models.ForeignKey(Professor, on_delete=models.PROTECT, related_name='turma_disciplinas')

    class Meta:
        db_table = 'turma_disciplina'
        ordering = ['turma', 'disciplina']
        constraints = [
            models.UniqueConstraint(fields=['turma', 'disciplina'], name='disciplina_unica_na_turma'),
        ]

    def __str__(self):
        return f'{self.disciplina} - {self.turma}'


class HorarioAula(models.Model):
    turma_disciplina = models.ForeignKey(TurmaDisciplina, on_delete=models.CASCADE, related_name='horarios')
    dia_semana = models.CharField(max_length=10, choices=DIAS_SEMANA, null=False)
    hora_inicio = models.TimeField(null=False)
    hora_fim = models.TimeField(null=False)

    class Meta:
        db_table = 'horario_aula'
        ordering = ['dia_semana', 'hora_inicio']

    def clean(self):
        if self.hora_inicio and self.hora_fim and self.hora_fim <= self.hora_inicio:
            raise ValidationError('A hora de fim deve ser depois da hora de início.')

    def __str__(self):
        return f'{self.get_dia_semana_display()} {self.hora_inicio:%H:%M}-{self.hora_fim:%H:%M}'


class Matricula(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.PROTECT, related_name='matriculas')
    turma = models.ForeignKey(Turma, on_delete=models.PROTECT, related_name='matriculas')
    data_matricula = models.DateField(default=timezone.localdate)

    class Meta:
        db_table = 'matricula'
        ordering = ['-data_matricula']
        constraints = [
            models.UniqueConstraint(fields=['aluno', 'turma'], name='matricula_unica_na-turma'),
        ]

    def __str__(self):
        return f'{self.aluno} - {self.turma}'
    
    
    def calcular_media(self, turma_disciplina):
        notas = self.notas.filter(turma_disciplina=turma_disciplina)
        if not notas:
            return None
        soma = sum(nota.valor for nota in notas)
        return round(soma / len(notas), 2)

        
    def calcular_frequencia(self, turma_disciplina):
        chamadas = self.frequencias.filter(turma_disciplina=turma_disciplina)
        if not chamadas:
            return None
        presencas = len([chamada for chamada in chamadas if chamada.presente])
        return round(presencas * 100 / len(chamadas), 1)