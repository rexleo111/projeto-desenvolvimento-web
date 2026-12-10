from rest_framework.permissions import BasePermission


class IsCoordenadorOrProfessor(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return user.is_superuser or user.perfil in ('COORDENADOR', 'PROFESSOR')


class IsAlunoOrCoordenador(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not user or not user.is_authenticated:
            return False
        return user.is_superuser or user.perfil in ('ALUNO', 'COORDENADOR')