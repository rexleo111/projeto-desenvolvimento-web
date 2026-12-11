from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers
from academico.models import Matricula, Turma, TurmaDisciplina


class TurmaDisciplinaSerializer(serializers.ModelSerializer):
    disciplina_id = serializers.IntegerField(source='disciplina.id', read_only=True)
    disciplina = serializers.CharField(source='disciplina.nome', read_only=True)
    professor_id = serializers.IntegerField(source='professor.id', read_only=True)
    professor = serializers.CharField(source='professor.nome', read_only=True)

    class Meta:
        model = TurmaDisciplina
        fields = ['id', 'disciplina_id', 'disciplina', 'professor_id', 'professor']


class TurmaSerializer(serializers.ModelSerializer):
    disciplinas = TurmaDisciplinaSerializer(source='turma_disciplinas', many=True, read_only=True)

    class Meta:
        model = Turma
        fields = ['id', 'nome', 'ano_letivo', 'ativa', 'disciplinas']


class BoletimSerializer(serializers.ModelSerializer):
    aluno_id = serializers.IntegerField(source='aluno.id', read_only=True)
    aluno = serializers.CharField(source='aluno.nome', read_only=True)
    turma_id = serializers.IntegerField(source='turma.id', read_only=True)
    turma = serializers.CharField(source='turma.nome', read_only=True)
    ano_letivo = serializers.IntegerField(source='turma.ano_letivo', read_only=True)
    disciplinas = serializers.SerializerMethodField()

    class Meta:
        model = Matricula
        fields = ['id', 'aluno_id', 'aluno', 'turma_id', 'turma', 'ano_letivo', 'disciplinas']

    @extend_schema_field(serializers.ListField(child=serializers.DictField()))
    def get_disciplinas(self, obj):
        resultado = []
        turma_disciplinas = obj.turma.turma_disciplinas.select_related('disciplina', 'professor').all()

        for td in turma_disciplinas:
            notas = obj.notas.filter(turma_disciplina=td)
            lista_notas = [
                {
                    'tipo': nota.tipo,
                    'valor': float(nota.valor),
                }
                for nota in notas
            ]
            media = obj.calcular_media(td)
            resultado.append({
                'disciplina_id': td.disciplina.id,
                'disciplina': td.disciplina.nome,
                'professor': td.professor.nome,
                'notas': lista_notas,
                'media': float(media) if media is not None else None,
                'frequencia': obj.calcular_frequencia(td),
            })

        return resultado