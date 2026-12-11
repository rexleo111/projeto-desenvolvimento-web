# Relatório de Segurança (SAST e DAST) – Colégio Novo Mundo

| Campo                | Detalhe                                                                        |
| :------------------- | :----------------------------------------------------------------------------- |
| **Data**             | 11/12/2026                                                                     |
| **Versão analisada** | `0.22.0` (atualização final sobre a análise inicial da versão `0.4.1`)         |
| **Escopo**           | Código-fonte (`src/`), `manage.py check --deploy` e inspeção dinâmica HTTP/HTML |

---

## 1. SAST (Análise Estática) – Bandit

* **Ferramenta:** `Bandit 1.9.4` (Python 3.14)
* **Escopo analisado:** `2.407` linhas Python em `src/`
* **Comandos executados:**
  * Código completo: `python -m bandit -r src -x src/staticfiles`
  * Código de produção (excluindo testes): `python -m bandit -r src -x "src/staticfiles,**/tests*.py"`

### 1.1. Achados na Execução Inicial (`0.22.0`) e Correções Aplicadas

* **Achados de produção (`Medium` – 2 ocorrências):**
  * **Regra:** `[B108:hardcoded_tmp_directory]` (`CWE-377`) | **Severidade:** Medium | **Confiança:** Medium
  * **Locais:** `src/config/settings.py` e `src/config/wsgi.py` – caminho literal `'/tmp/db.sqlite3'` usado na configuração do banco efêmero na Vercel.
  * **Correção aplicada:** substituição do caminho literal por `Path(tempfile.gettempdir()) / 'db.sqlite3'`.
* **Achados em arquivos de teste (`Low` – 19 ocorrências):**
  * **Regra:** `[B105/B106:hardcoded_password_*]` (`CWE-259`) | **Severidade:** Low | **Confiança:** Medium
  * **Locais:** exclusivamente em `src/*/tests.py` (`password='senha123'` em massa de testes unitários com banco em memória). Não representa risco em produção.

### 1.2. Reexecução Pós-Correção

| Escopo                                      | High | Medium | Low | Resultado                                                    |
| :------------------------------------------ | ---: | -----: | --: | :----------------------------------------------------------- |
| **Código de produção (`src/` sem `tests*`)**| `0`  | `0`    | `0` | **Aprovado sem pendências**                                  |
| **Código completo (`src/` com `tests*`)**   | `0`  | `0`    | `19`| Apenas credenciais fictícias (`senha123`) em testes unitários |

---

## 2. Verificação de Produção (`manage.py check --deploy`)

* **Comando executado (com `DJANGO_DEBUG=False` e `DJANGO_SECRET_KEY` via ambiente):**
  `python src/manage.py check --deploy`
* **Correções aplicadas em `src/config/settings.py`:**
  * Remoção da configuração `MAILERS` com `console.EmailBackend` (eliminou o erro `mail.E001`).
  * Ativação de `SECURE_PROXY_SSL_HEADER`, `SECURE_SSL_REDIRECT = True`, `SECURE_HSTS_SECONDS = 31536000`, `SESSION_COOKIE_SECURE = True` e `CSRF_COOKIE_SECURE = True` quando `DEBUG=False` (eliminou `security.W004` e `security.W008`).
* **Resultado pós-correção:** `0 errors`; restam apenas os 2 avisos opcionais de HSTS avançado (`security.W005` `includeSubDomains` e `security.W021` `preload`), mantidos desativados propositalmente por se tratar de deploy em subdomínio compartilhado `*.vercel.app`.

---

## 3. DAST (Análise Dinâmica) – Inspeção HTTP/HTML

* **Método:** Requisições HTTP/HTTPS simulando ambiente de produção (`DJANGO_DEBUG=False`) contra todas as rotas principais dos portais, área administrativa, API REST e rota inexistente, além de validação de proteção CSRF.

### 3.1. Rotas Testadas

| Rota                 | Método | Status HTTP        | Resultado Observado                                                                             |
| :------------------- | :----- | :----------------- | :---------------------------------------------------------------------------------------------- |
| `/`                  | `GET`  | `302 Found`        | Redireciona corretamente para `/login/`.                                                        |
| `/login/`            | `GET`  | `200 OK`           | Renderiza formulário com `method="post"` e `csrfmiddlewaretoken`.                               |
| `/login/` (sem CSRF) | `POST` | `403 Forbidden`    | Bloqueia submissão sem token CSRF válido.                                                       |
| `/aluno/`            | `GET`  | `302 Found`        | Redireciona usuário anônimo para `/login/?next=/aluno/`.                                        |
| `/professor/`        | `GET`  | `302 Found`        | Redireciona usuário anônimo para `/login/?next=/professor/`.                                    |
| `/coordenacao/`      | `GET`  | `302 Found`        | Redireciona usuário anônimo para `/login/?next=/coordenacao/`.                                  |
| `/admin/`            | `GET`  | `302 Found`        | Redireciona para `/admin/login/?next=/admin/` com `Cache-Control: no-cache, no-store, private`. |
| `/api/turmas/`       | `GET`  | `401 Unauthorized` | Bloqueia acesso sem token `Authorization: Token <chave>`.                                       |
| `/api/boletim/`      | `GET`  | `401 Unauthorized` | Bloqueia acesso sem token `Authorization: Token <chave>`.                                       |
| `/api/schema/`       | `GET`  | `200 OK`           | Expõe o esquema OpenAPI 3 da documentação da API.                                               |
| `/api/docs/swagger/` | `GET`  | `200 OK`           | Disponibiliza a interface Swagger UI para testes autenticados por token.                        |
| `/rota-inexistente/` | `GET`  | `404 Not Found`    | Retorna erro 404 padrão **sem** expor `URLconf` ou lista de rotas (`DEBUG=False`).              |

### 3.2. Controles Positivos Confirmados

* **Cabeçalhos de segurança ativos:** `X-Frame-Options: DENY`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: same-origin`, `Cross-Origin-Opener-Policy: same-origin` e `Strict-Transport-Security: max-age=31536000`.
* **Proteção CSRF e cookies:** `CsrfViewMiddleware` ativo (`403` em `POST` sem token), além de `SESSION_COOKIE_SECURE` e `CSRF_COOKIE_SECURE` habilitados em produção.
* **Controle de acesso por perfil:** todas as views dos portais exigem login e verificam o perfil (`ALUNO`, `PROFESSOR`, `COORDENADOR`), cobertas por testes automatizados.
* **Integridade de sub-recursos (SRI):** atributos `integrity="sha384-..."` mantidos nos scripts e estilos CDN do Bootstrap 5.

---

## 4. Evolução das Ações de Mitigação (`0.4.1` -> `0.22.0`)

| Item                         | Ação Aplicada                                                                                  | Status    |
| :--------------------------- | :--------------------------------------------------------------------------------------------- | :-------- |
| **Variáveis sensíveis**      | `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS` e `DJANGO_CSRF_TRUSTED_ORIGINS` via ambiente | Concluído |
| **Login com `method="get"`** | Alterado para `method="post"` com `{% csrf_token %}` e validação `403` sem CSRF                | Concluído |
| **Exposição de rotas em 404**| Mitigada com `DJANGO_DEBUG=False` em produção (verificado no DAST sem vazamento de `URLconf`)  | Concluído |
| **Caminho `/tmp` literal**   | Substituído por `tempfile.gettempdir()` em `settings.py` e `wsgi.py` (Bandit `B108` zerado)    | Concluído |
| **Endurecimento HTTPS/deploy**| `SECURE_SSL_REDIRECT`, `SECURE_HSTS_SECONDS`, cookies seguros e remoção de `MAILERS` de dev    | Concluído |
