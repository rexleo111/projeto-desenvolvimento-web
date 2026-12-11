from drf_spectacular.utils import OpenApiParameter, extend_schema, extend_schema_view
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from academico.models import Matricula, Turma
from .permissions import IsAlunoOrCoordenador, IsCoordenadorOrProfessor
from .serializers import BoletimSerializer, TurmaSerializer


class TurmaListAPIView(generics.ListAPIView):
    serializer_class = TurmaSerializer
    permission_classes = [IsAuthenticated, IsCoordenadorOrProfessor]

    def get_queryset(self):
        user = self.request.user
        queryset = Turma.objects.prefetch_related(
            'turma_disciplinas__disciplina',
            'turma_disciplinas__professor',
        )
        if user.perfil == 'PROFESSOR':
            return queryset.filter(turma_disciplinas__professor_id=user.id).distinct()
        return queryset


@extend_schema_view(
    get=extend_schema(
        parameters=[
            OpenApiParameter('aluno', int, description='Usado só pela coordenação. Número do aluno.'),
            OpenApiParameter('turma', int, description='Usado só pela coordenação. Número da turma.'),
        ],
    ),
)
class BoletimListAPIView(generics.ListAPIView):
    serializer_class = BoletimSerializer
    permission_classes = [IsAuthenticated, IsAlunoOrCoordenador]

    def get_queryset(self):
        user = self.request.user
        queryset = Matricula.objects.select_related('aluno', 'turma').prefetch_related(
            'turma__turma_disciplinas__disciplina',
            'turma__turma_disciplinas__professor',
            'notas',
            'frequencias',
        )
        if user.perfil == 'ALUNO':
            return queryset.filter(aluno_id=user.id)

        aluno_id = self.request.query_params.get('aluno')
        turma_id = self.request.query_params.get('turma')
        if aluno_id:
            queryset = queryset.filter(aluno_id=aluno_id)
        if turma_id:
            queryset = queryset.filter(turma_id=turma_id)
        return queryset