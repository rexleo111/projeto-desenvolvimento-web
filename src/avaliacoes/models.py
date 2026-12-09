from django.db import models
from django.utils import timezone
from academico.models import Matricula,TurmaDisciplina
from usuarios.models import Aluno, Professor

# Create your models here.

TIPOS_NOTA = [
    ('PARCIAL', 'Parcial'),
    ('FINAL', 'Final'),
]


class Nota(models.Model):
    matricula = models.ForeignKey(Matricula, on_delete=models.PROTECT, related_name='notas')
    turma_disciplina = models.ForeignKey(TurmaDisciplina, on_delete=models.PROTECT, related_name='notas')
    tipo = models.CharField(max_length=10, choices=TIPOS_NOTA, null=False)
    valor = models.DecimalField(max_digits=4, decimal_places=2, null=False)

    class Meta:
        db_table = 'nota'
        ordering = ['matricula', 'turma_disciplina', 'tipo']

    def __str__(self):
        return f'{self.matricula.aluno} - {self.turma_disciplina.disciplina}: {self.valor} ({self.get_tipo_display()})'


class Frequencia(models.Model):
    matricula = models.ForeignKey(Matricula, on_delete=models.PROTECT, related_name='frequencias')
    turma_disciplina = models.ForeignKey(TurmaDisciplina, on_delete=models.PROTECT, related_name='frequencia')
    data = models.DateField(default=timezone.localdate)
    presente = models.BooleanField(default=True)

    class Meta:
        db_table = 'frequencia'
        ordering = ['-data']
        constraints = [
            models.UniqueConstraint(fields=['matricula', 'turma_disciplina', 'data'], name='chamada_unica_por_dia'),
        ]

    def __str__(self):
        situacao = 'Presente' if self.presente else 'Falta'
        return f'{self.matricula.aluno} - {self.turma_disciplina.disciplina} - {self.data:%d/%m/%Y}: {situacao}'


class ObservacaoPedagogica(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.PROTECT, related_name='observacoes')
    professor = models.ForeignKey(Professor, on_delete=models.PROTECT, related_name='observacoes')
    texto = models.TextField(null=False)
    data = models.DateField(default=timezone.localdate)

    class Meta:
        db_table = 'observacao_pedagogica'
        ordering = ['-data']

    def __str__(self):
        return f'{self.aluno} - {self.data:%d/%m/%Y}'