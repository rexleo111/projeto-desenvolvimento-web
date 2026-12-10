# Relatório de Segurança (SAST e DAST) — Colégio Novo Mundo

| Campo                | Detalhe                                                          |
| :------------------- | :--------------------------------------------------------------- |
| **Data**             | 09/12/2026                                                       |
| **Versão analisada** | `0.4.1`                                                          |
| **Escopo**           | Código-fonte (`src/`) e execução local (`http://127.0.0.1:8000`) |

---

## 1. SAST (Análise Estática) — Bandit

* **Comando executado:** `bandit -r src` (507 linhas Python analisadas)
* **Achado inicial:**
  * **Regra:** `[B105:hardcoded_password_string]` (`CWE-259`) | **Severidade:** Low | **Confiança:** Medium
  * **Local:** `src/config/settings.py` (linha 23) — `SECRET_KEY` definida em texto plano no código-fonte.
* **Correção aplicada:**
  * Externalização de `SECRET_KEY` (`DJANGO_SECRET_KEY`) e `DEBUG` (`DJANGO_DEBUG`) via `os.environ.get` em `src/config/settings.py`.
  * Inclusão de `.env` e `bandit-report*.txt` no `.gitignore`.
* **Reexecução pós-correção:** `0 issues` encontradas; `python manage.py check` aprovado sem erros.

---

## 2. DAST (Análise Dinâmica) — Inspeção HTTP/HTML

* **Método:** Requisições HTTP (`curl.exe -i`) contra o servidor Django em execução local.

### 2.1. Rotas Testadas

| Rota               | Método | Status HTTP     | Resultado Observado                                                                                               |
| :----------------- | :----- | :-------------- | :---------------------------------------------------------------------------------------------------------------- |
| `/`                | `GET`  | `302 Found`     | Redireciona corretamente para `/login/`.                                                                          |
| `/login/`          | `GET`  | `200 OK`        | Renderiza o formulário de login.                                                                                  |
| `/admin/`          | `GET`  | `302 Found`     | Redireciona para `/admin/login/?next=/admin/` com `Cache-Control: no-cache, no-store, must-revalidate, privat e`. |
| `/usuarios/login/` | `GET`  | `404 Not Found` | Rota inexistente; exibiu o mapa completo de URLs registradas devido a `DEBUG=True`.                               |

### 2.2. Controles Positivos Confirmados

* **Cabeçalhos de segurança ativos:** `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: same-origin` e `Cross-Origin-Opener-Policy: same-origin`.
* **Integridade de sub-recursos (SRI):** Atributos `integrity="sha384-..."` presentes nos scripts e estilos CDN do Bootstrap 5.

### 2.3. Vulnerabilidades e Pontos de Atenção

1. **Formulário `/login/` utilizando `method="get"` (Severidade: Alta em produção):**
   * `<form method="get" action="/aluno/" novalidate>` expõe credenciais na URL/logs e não utiliza `{% csrf_token %}` (em fase de protótipo até a conclusão do módulo de autenticação).
2. **Exposição de rotas em páginas de erro `404` (Severidade: Média em produção):**
   * Causada por `DEBUG=True` ativo no ambiente de desenvolvimento local.

---

## 3. Ações de Mitigação

| Item                    | Ação Necessária                                                                        | Status    |
| :---------------------- | :------------------------------------------------------------------------------------- | :-------- |
| **Variáveis sensíveis** | Ler `DJANGO_SECRET_KEY` e `DJANGO_DEBUG` via variáveis de ambiente (`os.environ.get`). | Concluído |
