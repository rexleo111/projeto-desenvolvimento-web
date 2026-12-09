import requests
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.shortcuts import redirect, render

from .models import Usuario


def ir_para_portal(usuario):
    if usuario.perfil == 'ALUNO':
        return redirect('academico:aluno_inicio')
    if usuario.perfil == 'PROFESSOR':
        return redirect('academico:professor_inicio')
    if usuario.perfil == 'COORDENADOR':
        return redirect('academico:coordenacao_inicio')
    return redirect('usuarios:logout')


def acesso_negado(request):
    messages.error(request, "Permissão negada: esta área não pertence ao seu perfil.")
    return ir_para_portal(request.user)


def usuario_inativo(username, password):
    try:
        usuario = Usuario.objects.get(username=username)
    except Usuario.DoesNotExist:
        return False
    return not usuario.is_active and usuario.check_password(password)



def login_view(request):
    if request.user.is_authenticated:
        return ir_para_portal(request.user)

    username = ''
    if request.method == "POST":
        username = request.POST['usuario']
        password = request.POST['senha']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return ir_para_portal(user)
        if usuario_inativo(username, password):
            messages.error(request, "Usuário inativo.")
        else:
            messages.error(request, "Usuário ou senha inválidos.")
    return render(request, 'usuarios/login.html', {'usuario': username})


def logout_view(request):
    logout(request)
    return redirect('usuarios:login')



def buscar_cep(request):
    cep = "".join(c for c in request.GET.get("cep", "") if c.isdigit())
    if len(cep) != 8:
        return JsonResponse({"erro": "CEP inválido"}, status=400)

    try:
        dados = requests.get(f"https://viacep.com.br/ws/{cep}/json/", timeout=5).json()
    except Exception:
        return JsonResponse({"erro": "Erro ao consultar CEP"}, status=502)

    if dados.get("erro"):
        return JsonResponse({"erro": "CEP não encontrado"}, status=404)

    return JsonResponse({
        "cep": cep,
        "logradouro": dados.get("logradouro", ""),
        "bairro": dados.get("bairro", ""),
        "cidade": dados.get("localidade", ""),
        "estado": dados.get("uf", ""),
    })