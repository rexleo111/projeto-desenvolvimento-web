import requests
from django.http import JsonResponse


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