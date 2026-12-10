import requests
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import redirect, render
from .forms import EnderecoForm, UsuarioEdicaoForm, UsuarioForm
from .models import Aluno, Coordenador, Endereco, Professor, Usuario

MODELOS_POR_PERFIL = {
    'ALUNO': Aluno,
    'PROFESSOR': Professor,
    'COORDENADOR': Coordenador,
}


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
    
@login_required(login_url='usuarios:login')
def listar_usuarios(request):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    usuarios = Usuario.objects.exclude(perfil='')
    return render(request, 'usuarios/coordenacao/listar_usuarios.html', {'usuarios': usuarios})


@login_required(login_url='usuarios:login')
def cadastrar_usuario(request, perfil):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    if perfil not in MODELOS_POR_PERFIL:
        messages.error(request, "Perfil inválido.")
        return redirect('usuarios:listar_usuarios')

    Modelo = MODELOS_POR_PERFIL[perfil]
    if request.POST:
        form = UsuarioForm(request.POST, instance=Modelo())
        endereco_form = EnderecoForm(request.POST)
        if form.is_valid() and endereco_form.is_valid():
            usuario = form.save(commit=False)
            usuario.set_password(form.cleaned_data['senha'])
            usuario.perfil = perfil
            usuario.save()
            endereco = endereco_form.save(commit=False)
            endereco.usuario = usuario
            endereco.save()
            messages.success(request, "Usuário cadastrado com sucesso.")
            return redirect('usuarios:listar_usuarios')
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = UsuarioForm()
        endereco_form = EnderecoForm()
    return render(
        request,
        'usuarios/coordenacao/form_usuario.html',
        {'form': form, 'endereco_form': endereco_form, 'perfil': perfil},)


@login_required(login_url='usuarios:login')
def alterar_usuario(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    usuario = Usuario.objects.get(pk=id)
    endereco = Endereco.objects.filter(usuario=usuario).first()
    if request.POST:
        form = UsuarioEdicaoForm(request.POST, instance=usuario)
        endereco_form = EnderecoForm(request.POST, instance=endereco)
        if form.is_valid() and endereco_form.is_valid():
            form.save()
            endereco = endereco_form.save(commit=False)
            endereco.usuario = usuario
            endereco.save()
            messages.success(request, "Usuário alterado com sucesso.")
            return redirect('usuarios:listar_usuarios')
        messages.error(request, "Erro no preenchimento do formulário.")
    else:
        form = UsuarioEdicaoForm(instance=usuario)
        endereco_form = EnderecoForm(instance=endereco)
    return render(
        request,
        'usuarios/coordenacao/form_usuario.html',
        {'form': form, 'endereco_form': endereco_form, 'editar': True},
    )


@login_required(login_url='usuarios:login')
def inativar_usuario(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    usuario = Usuario.objects.get(pk=id)
    
    if usuario == request.user:
        messages.error(request, "Você não pode inativar o seu próprio usuário.")
        return redirect('usuarios:listar_usuarios')
    
    if request.POST:
        usuario.is_active = False
        usuario.save()
        messages.success(request, "Usuário inativado com sucesso.")
        return redirect('usuarios:listar_usuarios')
    return render(request, 'usuarios/coordenacao/inativar_usuario.html', {'usuario': usuario})


@login_required(login_url='usuarios:login')
def reativar_usuario(request, id):
    if request.user.perfil != 'COORDENADOR':
        return acesso_negado(request)
    usuario = Usuario.objects.get(pk=id)

    if usuario.is_active:
        messages.error(request, "Este usuário já está ativo.")
        return redirect('usuarios:listar_usuarios')

    if request.POST:
        usuario.is_active = True
        usuario.save()
        messages.success(request, "Usuário reativado com sucesso.")
        return redirect('usuarios:listar_usuarios')
    return render(request, 'usuarios/coordenacao/reativar_usuario.html', {'usuario': usuario})