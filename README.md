# Colégio Novo Mundo

[![Status](https://img.shields.io/badge/status-[concluído]-brightgreen)]()
[![Versão](https://img.shields.io/badge/versão-[1.0.1]-blue)]()
[![Licença](https://img.shields.io/badge/licença-[acadêmica]-lightgrey)]()

**Instituição:** Centro Universitário de Brasília (UniCEUB)<br>
**Curso:** Ciência da Computação<br>
**Disciplina:** Desenvolvimento Web<br>
**Turma / Semestre:** 2026.2<br>
**Professor(a):** Felippe Pires Ferreira<br>
**Status do projeto:** Concluído (publicado em produção)<br>

---

## Sumário

- [Colégio Novo Mundo](#colégio-novo-mundo)
  - [Sumário](#sumário)
  - [1. Descrição do projeto](#1-descrição-do-projeto)
    - [Objetivos](#objetivos)
    - [Público-alvo](#público-alvo)
  - [2. Funcionalidades](#2-funcionalidades)
    - [Requisitos não funcionais](#requisitos-não-funcionais)
  - [3. Demonstração](#3-demonstração)
  - [4. Tecnologias utilizadas](#4-tecnologias-utilizadas)
  - [5. Arquitetura](#5-arquitetura)
    - [Componentes](#componentes)
    - [Camadas do Django](#camadas-do-django)
    - [Como funciona](#como-funciona)
    - [Decisões relevantes](#decisões-relevantes)
    - [API externa](#api-externa)
    - [Endpoints principais](#endpoints-principais)
  - [6. Organização dos diretórios](#6-organização-dos-diretórios)
  - [7. Participantes](#7-participantes)
  - [8. Como executar](#8-como-executar)
    - [Pré-requisitos](#pré-requisitos)
    - [Instalação e execução](#instalação-e-execução)
    - [Implantação](#implantação)
  - [9. Configuração](#9-configuração)
  - [10. Testes](#10-testes)
  - [11. Uso de inteligência artificial](#11-uso-de-inteligência-artificial)
    - [Declaração de uso](#declaração-de-uso)
  - [12. Contribuição e fluxo de trabalho](#12-contribuição-e-fluxo-de-trabalho)
    - [Branches](#branches)
    - [Commits](#commits)
    - [Passos adotados](#passos-adotados)
  - [13. Histórico de versões](#13-histórico-de-versões)
  - [14. Limitações e próximos passos](#14-limitações-e-próximos-passos)
    - [Problemas conhecidos](#problemas-conhecidos)
    - [Roadmap](#roadmap)
  - [15. Licença, referências e contato](#15-licença-referências-e-contato)
    - [Documentação complementar](#documentação-complementar)
    - [Referências](#referências)
    - [Contato](#contato)

---

## 1. Descrição do projeto

Instituições de ensino frequentemente enfrentam desafios na centralização e digitalização do acompanhamento acadêmico. A gestão manual ou fragmentada de diários de classe, notas, frequências e materiais didáticos gera inconsistências de dados, atraso na comunicação entre a coordenação, docentes e discentes, e sobrecarga administrativa.

O Sistema de Gestão Escolar surge para unificar esses fluxos, automatizando processos operacionais e provendo interfaces dedicadas para cada perfil de usuário.

A implementação de uma solução web desenvolvida em Python com o ecossistema Django oferece alta produtividade, robustez em segurança e facilidade de manutenção.

### Objetivos

- **Objetivo geral:** desenvolver uma aplicação web de gestão escolar utilizando Python e Django.
- **Objetivos específicos:**
  - Oferecer autenticação e autorização por perfil (Aluno, Professor e Coordenação), de modo que cada usuário acesse apenas os módulos permitidos.
  - Permitir que a Coordenação cadastre, edite e inative usuários, organize turmas (disciplinas, professores e horários), matricule alunos e emita relatórios de rendimento escolar.
  - Permitir que o Professor visualize suas turmas e alunos, registre frequência por aula, lance e atualize notas e registre observações pedagógicas.
  - Permitir que o Aluno consulte o boletim atualizado, o percentual de frequência por disciplina, a grade horária e as disciplinas matriculadas.
  - Disponibilizar uma API REST própria para consulta de dados de turmas, alunos e notas.
  - Integrar uma API externa de consulta de CEP para preencher automaticamente o endereço no cadastro de usuários.

### Público-alvo

- **Alunos:** estudantes matriculados que precisam acompanhar seu desempenho acadêmico e boletins.
- **Professores:** corpo docente responsável pelo lançamento de avaliações, frequências e observações pedagógicas.
- **Coordenação pedagógica/administrativa:** gestores responsáveis pela estrutura curricular, pelas turmas e pelas matrículas.

---

## 2. Funcionalidades

| Funcionalidade                | Casos de uso     | Descrição                                                                                                           | Status       |
| ----------------------------- | ---------------- | ------------------------------------------------------------------------------------------------------------------- | ------------ |
| Autenticação por perfil       | UC01             | Login com direcionamento ao portal do perfil (Aluno, Professor ou Coordenação) e bloqueio de áreas de outros perfis | Concluída    |
| Boletim escolar               | UC02             | Consulta de notas, médias e frequência por disciplina, sempre atualizadas                                           | Concluída    |
| Consulta de frequência        | UC03             | Percentual de frequência do aluno por disciplina                                                                    | Concluída    |
| Grade horária e disciplinas   | UC04, UC05       | Consulta da grade horária e das disciplinas em que o aluno está matriculado                                         | Concluída    |
| Alunos da turma               | UC06             | Lista de turmas e alunos sob responsabilidade do professor                                                          | Concluída    |
| Registro de frequência        | UC07             | Chamada por aula, com presença ou ausência de cada aluno                                                            | Concluída    |
| Lançamento de notas           | UC08             | Registro e atualização de notas parciais e finais                                                                   | Concluída    |
| Observações pedagógicas       | UC09             | Registro de observações do professor sobre o aluno                                                                  | Concluída    |
| Cadastro de usuários          | UC10, UC11, UC12 | Cadastro de alunos, professores e coordenadores                                                                     | Concluída    |
| Manutenção de usuários        | UC13, UC14       | Edição e inativação de usuários (sem exclusão, para preservar o histórico)                                          | Concluída    |
| Cadastro de disciplinas       | UC15             | Cadastro das disciplinas oferecidas                                                                                 | Concluída    |
| Organização de turmas         | UC16             | Criação de turmas e alocação de disciplinas, professores e horários                                                 | Concluída    |
| Matrícula                     | UC17             | Matrícula de alunos ativos em turmas ativas                                                                         | Concluída    |
| Relatório de rendimento       | UC18             | Relatório consolidado de médias e frequência dos alunos de uma turma                                                | Concluída    |
| API REST própria              | Sem caso de uso  | Endpoints autenticados para consulta de dados de turmas, alunos e notas (Django REST Framework)                     | Concluída    |
| Consulta de CEP (API externa) | Sem caso de uso  | Preenchimento automático do endereço no cadastro de usuários a partir do CEP                                        | Concluída    |

### Requisitos não funcionais

- **Plataforma:** o sistema deve ser desenvolvido em Python 3.x com o framework Django.
- **Persistência:** banco de dados relacional SQLite.
- **Interoperabilidade:** a API REST própria deve seguir os padrões REST, com uso correto dos verbos HTTP e dos códigos de status.
- **Segurança:** os dados de entrada devem ser validados no servidor, as senhas devem ser armazenadas com hash e o acesso aos módulos deve ser restrito ao perfil do usuário.
- **Configuração:** chaves, credenciais e demais configurações sensíveis devem ficar em variáveis de ambiente, fora do código versionado.
- **Usabilidade:** a interface deve ser responsiva e funcionar em navegadores web modernos, no computador e no celular.
- **Disponibilidade:** o sistema deve ser publicado em ambiente acessível pela internet, com acesso via HTTPS.

---

## 3. Demonstração

<div align="center">
  <img src="images/pagina-inicial-gestor.png" alt="Tela principal do Gestor" width="700">
  <br>
  <sub><em>Página inicial do portal do gestor implementada em Django e Bootstrap</em></sub>
</div><br>

| Tela                     | Perfil    | Descrição                                                                                                  |
| ------------------------ | --------- | ---------------------------------------------------------------------------------------------------------- |
| **Login e Autenticação** | Geral     | Porta de entrada do sistema com direcionamento seguro e exclusivo para o painel de cada usuário.           |
| **Painel de Relatórios** | Gestor    | Visão macro do rendimento da escola, com filtros globais de turmas e disciplinas.                          |
| **Cadastro de Usuários** | Gestor    | Interface de matrícula e registros, contando com o preenchimento automático de endereço via API (ViaCEP).  |
| **Diário de Classe**     | Professor | Ambiente operacional do docente para registro de notas, frequências aula a aula e observações pedagógicas. |
| **Dashboard Acadêmico**  | Aluno     | Portal para o estudante consultar seu boletim atualizado, horários e percentual de assiduidade.            |

**Aplicação publicada (HTTPS):** <https://projeto-desenvolvimento-web-peach.vercel.app><br>
**Documentação interativa da API (Swagger):** <https://projeto-desenvolvimento-web-peach.vercel.app/api/docs/swagger/><br>
**Vídeo / protótipo:** [Protótipo no Figma](https://www.figma.com/design/cAJrIk7QkixGKrLY4Uz5SJ/Sistema-do-Col%C3%A9gio-Novo-Mundo---Desenv.-Web?node-id=13-1013&t=HCLjpIyPsiWtdfyE-1)

---

## 4. Tecnologias utilizadas

| Camada             | Tecnologia                               | Versão         |
| ------------------ | ---------------------------------------- | -------------- |
| Linguagem          | Python                                   | 3.12+          |
| Frontend           | Django Templates, HTML5, CSS3, Bootstrap, JavaScript | Bootstrap 5.3.3 |
| Backend            | Django, DRF, drf-spectacular, Requests, WhiteNoise   | 6.1.4 / 3.18.3 / 0.30.0 / 2.34.2 / 6.9.0 |
| Banco de dados     | SQLite                                   | 3              |
| Testes e segurança | Django TestCase, Bandit (SAST)           | —              |
| Outras ferramentas | Git, GitHub, Figma, Draw.io              | —              |

---

## 5. Arquitetura

O sistema segue uma arquitetura web cliente-servidor construída com Django. A ideia é separar a interface, as regras de negócio e o armazenamento dos dados.

### Componentes

| Componente                     | Função                                                                         |
| ------------------------------ | ------------------------------------------------------------------------------ |
| Cliente (navegador web)        | Telas por onde Alunos, Professores e Coordenação usam o sistema.               |
| Servidor de aplicação (Django) | Recebe os pedidos, verifica o perfil do usuário e aplica as regras de negócio. |
| Banco de dados (SQLite)        | Guarda os dados do sistema.                                                    |
| Serviço externo (API ViaCEP)   | Devolve o endereço a partir do CEP informado no cadastro.                      |

### Camadas do Django

- **Models:** representam as classes do domínio (Usuario, Turma, Matricula, Nota etc.) e fazem o acesso ao banco.
- **Forms:** validam os dados enviados nos formulários de cadastro e edição no servidor.
- **Views:** recebem as requisições, checam as permissões e aplicam as regras de negócio.
- **Templates:** montam as páginas HTML que o navegador exibe.
- **Django REST Framework:** expõe parte dos dados em formato JSON pela API REST própria.

### Como funciona

1. O usuário acessa uma tela pelo navegador.
2. O Django recebe o pedido, confere se o perfil tem permissão e executa a regra de negócio.
3. Quando precisa, o Django lê ou grava os dados no banco SQLite.
4. O Django devolve uma página HTML (telas) ou um JSON (API REST).
5. No cadastro de usuário, o navegador consulta o endpoint interno `/buscar-cep/`, que consome a API ViaCEP e devolve o endereço para preenchimento automático.

### Decisões relevantes

- **SQLite** como banco de dados, por ser simples de configurar.
- **Inativar em vez de excluir:** usuários e turmas são inativados, para preservar o histórico de notas e frequências.
- **Média e frequência calculadas:** os valores são calculados a partir das notas e chamadas registradas, sem guardar o resultado no banco.

### API externa

- **Serviço:** ViaCEP.
- **Finalidade:** preencher automaticamente o endereço (logradouro, bairro, cidade e estado) no cadastro de usuários, a partir do CEP. Esses dados correspondem à classe Endereco do diagrama de classes.
- **Plano de integração:** [`docs/API/Plano de Integração Externa - Proj Web.docx.pdf`](<docs/API/Plano de Integração Externa - Proj Web.docx.pdf>)

Resumo do plano de integração:

- **Por que o ViaCEP:** é gratuito, não exige cadastro nem chave de acesso, precisa de uma única chamada por CEP e devolve os dados em JSON.
- **Onde é usado:** nos casos de uso Cadastrar aluno, Cadastrar professor, Cadastrar coordenador e Editar usuário. O preenchimento do endereço é obrigatório no cadastro e na edição.
- **Endpoint consumido:** `GET https://viacep.com.br/ws/{cep}/json/`, com o CEP de 8 números, sem ponto e sem hífen.
- **Dados utilizados:** `cep`, `logradouro`, `bairro`, `localidade` (cidade) e `uf` (estado), guardados na classe Endereco. Os campos continuam editáveis depois de preenchidos.
- **Limites:** o sistema só chama o ViaCEP quando o CEP tem 8 números e faz uma consulta por vez, para evitar bloqueio por uso em massa.
- **Indisponibilidade:** se o ViaCEP falhar (CEP não encontrado, demora acima de 5 segundos, serviço fora do ar, resposta inválida ou bloqueio), o cadastro não trava. O sistema avisa a coordenação e libera o preenchimento manual do endereço.

### Endpoints principais

A API REST própria usa a URL base `/api/`, responde em JSON e exige autenticação por token no cabeçalho `Authorization` (exceto no login). As listas são paginadas com 20 itens por página.

| Método | Rota               | Quem pode usar          | Descrição                                                               |
| ------ | ------------------ | ----------------------- | ----------------------------------------------------------------------- |
| `POST` | `/api/auth/token/` | Qualquer pessoa         | Faz login e devolve o token de acesso                                   |
| `GET`  | `/api/turmas/`     | Coordenação e Professor | Lista as turmas com suas disciplinas e professores                      |
| `GET`  | `/api/boletim/`      | Aluno e Coordenação     | Mostra o boletim do aluno, com notas, média e frequência por disciplina |
| `GET`  | `/api/schema/`       | Público (documentação)  | Esquema OpenAPI 3 gerado pelo `drf-spectacular`                         |
| `GET`  | `/api/docs/swagger/` | Público (documentação)  | Documentação interativa da API (Swagger UI)                             |
| `GET`  | `/api/docs/redoc/`   | Público (documentação)  | Documentação de referência da API (ReDoc)                               |

Documentação completa da API: [`docs/API/Contrato Inicial da API - Proj Web.docx.pdf`](<docs/API/Contrato Inicial da API - Proj Web.docx.pdf>)

---

## 6. Organização dos diretórios

```text
.
├── README.md                                           # Documentação principal do projeto
├── requirements.txt                                    # Dependências Python do projeto
├── vercel.json                                         # Configuração de build e roteamento para a Vercel
├── docs/                                               # Documentação do projeto
│   ├── API/
│   │   ├── Contrato Inicial da API - Proj Web.docx.pdf     # Contrato inicial da API REST própria
│   │   └── Plano de Integração Externa - Proj Web.docx.pdf # Plano de integração com o ViaCEP
│   ├── modelagem/
│   │   ├── banco-de-dados/
│   │   │   ├── Arquitetura da Aplicação.drawio.png     # Diagrama de arquitetura
│   │   │   ├── Documentação de Arquitetura e Implantação.pdf
│   │   │   ├── modelo logico.drawio.png                # Modelo lógico de dados
│   │   │   ├── diagrama-er.pdf                         # Modelo conceitual (em elaboração)
│   │   │   └── modelo-logico.pdf                       # Modelo lógico (em elaboração)
│   │   ├── casos-de-uso/
│   │   │   ├── Diagrama de caso de uso gest escolar    # Fonte editável do diagrama (draw.io)
│   │   │   └── Especificacoes-casos-de-uso.docx.pdf    # Catálogo, diagrama e especificações
│   │   └── classes/
│   │       ├── diagrama-classes.docx.pdf               # Diagrama, responsabilidades e relacionamentos
│   │       └── diagrama_classesv2.jpg                  # Imagem do diagrama de classes
│   ├── planejamento/
│   │   └── Planejamento - Proj Web.docx.pdf            # Responsáveis, backlog, marcos e riscos
│   ├── prototipo/
│   │   └── README.md                                   # Identidade visual e link do Figma
│   ├── seguranca/
│   │   └── relatorio-seguranca.md                      # Relatório de análises SAST (Bandit) e DAST
│   └── visao/
│       └── documento_de_visao.md                       # Documento de Visão
├── images/                                             # Figuras da documentação geral do repositório
└── src/                                                # Código-fonte da aplicação Django
    ├── manage.py                                       # Utilitário de linha de comando do Django
    ├── config/                                         # Configurações globais e rotas raiz
    ├── usuarios/                                       # Perfis, autenticação, CRUD de usuários e consulta ViaCEP
    ├── academico/                                      # CRUD de disciplinas/turmas, alocações, matrículas e portais
    ├── avaliacoes/                                     # Notas, frequências e observações pedagógicas
    ├── api/                                            # Endpoints REST autenticados (DRF), serializers e testes
    ├── templates/                                      # Templates base compartilhados (base.html, base_portal.html, messages.html)
    └── static/                                         # CSS e ícones compartilhados dos portais
```

| Diretório                        | Função                                                                       |
| -------------------------------- | ---------------------------------------------------------------------------- |
| `docs/API/`                      | Contrato inicial da API REST própria e plano de integração com a API externa |
| `docs/modelagem/banco-de-dados/` | Arquitetura e modelo de dados do sistema                                     |
| `docs/modelagem/casos-de-uso/`   | Especificações dos casos de uso e fonte editável do diagrama                 |
| `docs/modelagem/classes/`        | Diagrama de classes do domínio                                               |
| `docs/planejamento/`             | Planejamento do projeto: responsáveis, backlog, estratégia, marcos e riscos  |
| `docs/prototipo/`                | Identidade visual, paleta de cores, tipografia e acesso ao protótipo Figma   |
| `docs/seguranca/`                | Relatórios de verificação de segurança (SAST e DAST)                         |
| `docs/visao/`                    | Documento de Visão: contexto, objetivos, escopo, restrições e riscos         |
| `images/`                        | Figuras da documentação geral do repositório                                 |
| `src/`                           | Aplicação web Django (apps `config`, `usuarios`, `academico`, `avaliacoes`, `api`) |

---

## 7. Participantes

| Nome                         | Matrícula | Função no projeto                       |
| ---------------------------- | --------- | --------------------------------------- |
| João Gabriel Torres          | 22503395  | Prototipação e frontend                 |
| João Vitor Mendes Peres      | 22503802  | Arquitetura e modelagem                 |
| Leonardo Cespedes Paes Huard | 22505698  | Modelagem de dados e análise do negócio |

**Professor(a) responsável:** Felippe Pires Ferreira

---

## 8. Como executar

### Pré-requisitos

- Git
- Python 3.12+

### Instalação e execução

```bash
# 1. Clonar o repositório
git clone https://github.com/rexleo111/projeto-desenvolvimento-web.git
cd projeto-desenvolvimento-web

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux / macOS:
# source .venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Aplicar migrações do banco de dados
python src/manage.py migrate

# 5. (Opcional) Carregar dados iniciais de demonstração
python src/manage.py carregar_dados_demo --senha "<sua-senha-demo>"

# 6. Executar a aplicação
python src/manage.py runserver
```

**Acesso local:** `http://127.0.0.1:8000/`

**Contas de demonstração** (criadas por `carregar_dados_demo`, com a senha definida em `DJANGO_DEMO_PASSWORD` ou `--senha`):
- **Gestor:** `gestor`
- **Professor:** `professor`
- **Aluno:** `aluno` (além de `aluno2` e `aluno3`)

### Implantação

- **URL de produção (HTTPS):** <https://projeto-desenvolvimento-web-peach.vercel.app>
- **Plataforma:** Vercel (runtime Python WSGI via `vercel.json` e `src/config/wsgi.py`), com acesso via HTTPS e estáticos servidos por `WhiteNoise`.
- **Variáveis de ambiente na Vercel:** configurar `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, `DJANGO_DEMO_PASSWORD` (para habilitar a carga automática dos usuários demo) e (se usar domínio próprio) `DJANGO_ALLOWED_HOSTS` e `DJANGO_CSRF_TRUSTED_ORIGINS`.
- **Carga inicial na Vercel:** no cold start, o `wsgi.py` inicializa o banco SQLite gravável em `/tmp/db.sqlite3` executando `migrate` e (quando `DJANGO_DEMO_PASSWORD` estiver definida) `carregar_dados_demo` automaticamente para demonstração.

---

## 9. Configuração

| Variável                      | Obrigatória             | Descrição                                                   | Exemplo                          |
| ----------------------------- | ----------------------- | ----------------------------------------------------------- | -------------------------------- |
| `DJANGO_SECRET_KEY`           | Obrigatória em produção | Chave secreta usada pelo Django para sessões                | `[gerar localmente]`             |
| `DJANGO_DEBUG`                | Não (padrão: `True`)    | Habilita ou desabilita o modo de depuração                  | `False`                          |
| `DJANGO_ALLOWED_HOSTS`        | Não (padrão `.vercel.app` na Vercel) | Hosts permitidos separados por vírgula           | `meu-app.vercel.app`             |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | Não (padrão `https://*.vercel.app`)  | Origens confiáveis para CSRF separadas por vírgula | `https://meu-app.vercel.app`   |
| `DJANGO_DEMO_PASSWORD`        | Não (obrigatória para carga demo automática) | Senha inicial das contas criadas por `carregar_dados_demo` | `[definir localmente]`       |

Credenciais e chaves reais devem ficar apenas em variáveis de ambiente / arquivo `.env` (não versionado).

---

## 10. Testes

```bash
python src/manage.py check
python src/manage.py test usuarios academico avaliacoes api
```

| Tipo      | Ferramenta          | O que verifica                                                              |
| --------- | ------------------- | --------------------------------------------------------------------------- |
| Unitários | Django `TestCase`   | Autenticação, permissões, CRUDs, portais, avaliações, cálculos, dados demo e API REST (25 testes) |
| Segurança | Bandit (SAST), `check --deploy` e DAST | Análise estática (`0` issues em produção), cabeçalhos HTTPS, CSRF e controle de acesso ([relatório](docs/seguranca/relatorio-seguranca.md)) |
| Manuais   | Navegador / Postman | Fluxos de login, portais, Swagger/ReDoc e integração ViaCEP                 |

**Cobertura atual:** 25 testes automatizados aprovados (`usuarios`, `academico`, `avaliacoes` e `api`); cobertura percentual de linhas não medida.

---

## 11. Uso de inteligência artificial

Este repositório segue a política de uso de IA da disciplina (semáforo pedagógico):

![Política de uso de IA — semáforo](images/semaforo.png)

| Situação                    | Significado                                                                 |
| --------------------------- | --------------------------------------------------------------------------- |
| **Vermelho — uso proibido** | Atividades de autonomia intelectual (ex.: provas presenciais sem consulta). |
| **Amarelo — uso limitado**  | IA pode ser ferramenta auxiliar, desde que haja declaração de uso.          |
| **Verde — uso permitido**   | Uso livre ao longo da atividade acadêmica.                                  |

### Declaração de uso

- **Houve uso de IA neste projeto?** Sim
- **Ferramentas utilizadas:** Claude, Gemini
- **Finalidade:** Construção de front-end, revisão de texto, formatação de documentos, geração de exemplos, tirar dúvidas de modelagem
- **O que NÃO foi delegado à IA:** Processo de definição de arquitetura, modelagem, parte central do conteúdo dos documentos

---

## 12. Contribuição e fluxo de trabalho

### Branches

- `main` — versão estável para avaliação
- `feat/[nome]` — nova funcionalidade
- `fix/[nome]` — correção de defeito
- `sec/[nome]` — ajustes e validações de segurança
- `docs/[nome]` — alterações só de documentação

### Commits

Use mensagens curtas no imperativo seguindo **Conventional Commits**, por exemplo:

- `feat(professor): adiciona telas do portal do professor`
- `fix(usuarios): corrige link de logout no portal`
- `docs(readme): atualiza instruções de execução`

### Passos adotados

1. Criar uma branch a partir de `main`.
2. Implementar e testar localmente.
3. Abrir um _pull request_ para revisão do grupo.
4. Só então integrar à branch principal.

**Repositório e pull requests:** [GitHub — projeto-desenvolvimento-web](https://github.com/rexleo111/projeto-desenvolvimento-web/pulls)

---

## 13. Histórico de versões

| Versão   | Data       | Descrição                                                                              |
| -------- | ---------- | -------------------------------------------------------------------------------------- |
| `1.0.1`  | 11/12/2026 | Corrige sessão entre instâncias serverless na Vercel e conclui roadmap                 |
| `1.0.0`  | 11/12/2026 | Versão final publicada na Vercel (HTTPS), com carga demo por ambiente, SAST/DAST e 24 testes |
| `0.22.0` | 11/12/2026 | Padroniza telas do professor, amplia testes, configura deploy na Vercel e atualiza SAST/DAST |
| `0.21.0` | 10/12/2026 | Adiciona exclusão de alocação na coordenação                                           |
| `0.20.1` | 10/12/2026 | Padroniza regra de situação no relatório do professor                                  |
| `0.20.0` | 10/12/2026 | Integra relatório da turma no portal do professor                                      |
| `0.19.0` | 10/12/2026 | Integra lançamento de notas, frequência e observações no portal do professor           |
| `0.18.1` | 10/12/2026 | Adiciona testes automatizados nos apps usuários, acadêmico e avaliações                |
| `0.18.0` | 10/12/2026 | Integra relatórios de rendimento e alocação do gestor com o banco                      |
| `0.17.0` | 10/12/2026 | Integra portal do aluno com disciplinas, horários, boletim e observações               |
| `0.16.0` | 10/12/2026 | Integra tela inicial do professor e remove cards de resumo do dia                      |
| `0.15.1` | 10/12/2026 | Atualiza versão do Django REST Framework para 3.18.3 e tecnologias do README           |
| `0.15.0` | 10/12/2026 | Adiciona validação e persistência obrigatória de endereço no cadastro de usuários      |
| `0.14.0` | 10/12/2026 | Implementa API REST própria com autenticação por token e inclui relatório de segurança |
| `0.13.0` | 10/12/2026 | Adiciona matrícula de alunos em turmas, reativação de usuários e telas finais do gestor |
| `0.12.0` | 10/12/2026 | Adiciona alocação de professores em disciplinas e cadastro de horários de aula         |
| `0.11.0` | 09/12/2026 | Adiciona portal do gestor e integra CRUDs de usuários, disciplinas e turmas            |
| `0.10.0` | 09/12/2026 | Adiciona CRUD de turmas no app acadêmico                                               |
| `0.9.0`  | 09/12/2026 | Adiciona CRUD de disciplinas no app acadêmico                                          |
| `0.8.0`  | 09/12/2026 | Adiciona CRUD de usuários no app usuários                                              |
| `0.7.0`  | 09/12/2026 | Adiciona telas do portal do professor                                                  |
| `0.6.0`  | 09/12/2026 | Adiciona login por perfil, controle de acesso e logout                                 |
| `0.5.0`  | 09/12/2026 | Adiciona models do app avaliações                                                      |
| `0.4.1`  | 09/12/2026 | Configura variáveis de ambiente para segurança e valida SAST (Bandit)                  |
| `0.4.0`  | 08/12/2026 | Adiciona telas de login e portal do aluno                                              |
| `0.3.0`  | 08/12/2026 | Adiciona integração com API ViaCEP                                                     |
| `0.2.0`  | 08/12/2026 | Adiciona models do app acadêmico                                                       |
| `0.1.0`  | 08/12/2026 | Cria projeto Django e models de usuário                                                |
| `0.0.7`  | 09/10/2026 | Adiciona documentação do protótipo e atualiza README                                   |
| `0.0.6`  | 09/10/2026 | Adicionar Modelo Lógico e arquitetura da aplicação                                     |
| `0.0.5`  | 08/10/2026 | Adicionar planejamento                                                                 |
| `0.0.4`  | 08/10/2026 | Adicionar contrato inicial da API                                                      |
| `0.0.3`  | 08/10/2026 | Adicionar plano de integração externa com api do Via CEP                               |
| `0.0.2`  | 08/10/2026 | Preenchimento inicial do README                                                        |
| `0.0.1`  | 07/10/2026 | Estrutura inicial do repositório                                                       |

---

## 14. Limitações e próximos passos

### Problemas conhecidos

- Todos os três portais (Aluno, Professor e Gestor) e a API REST (com Swagger/ReDoc) estão integrados ao banco de dados.
- Na implantação em ambiente serverless da Vercel, o banco SQLite é inicializado em `/tmp/db.sqlite3` com dados de demonstração a cada *cold start* (persistência efêmera adequada apenas para demonstração acadêmica).

### Roadmap

- [x] Documentação da Fase 1 completa no repositório.
- [x] Projeto Django criado, com os models e o login funcionando.
- [x] Cadastros de usuários, disciplinas, turmas, alocações e matrícula.
- [x] API REST própria com autenticação por token e testes automatizados.
- [x] Portal do aluno e relatórios de rendimento do gestor integrados ao banco.
- [x] Lançamentos do portal do professor (notas, frequência e observações) integrados ao banco.
- [x] Validação final de segurança (SAST/DAST) e configuração HTTPS para produção.
- [x] Publicação final na Vercel (HTTPS) com dados de demonstração.
- [x] Apresentação da Fase 2.

---

## 15. Licença, referências e contato

**Licença:** uso exclusivamente acadêmico.

Este material destina-se a fins educacionais. Verifique com a disciplina se o código pode ser reutilizado fora do curso.

### Documentação complementar

- Documento de Visão: [`docs/visao/documento_de_visao.md`](docs/visao/documento_de_visao.md)
- Casos de uso (catálogo, diagrama e especificações): [`docs/modelagem/casos-de-uso/Especificacoes-casos-de-uso.docx.pdf`](docs/modelagem/casos-de-uso/Especificacoes-casos-de-uso.docx.pdf)
- Diagrama de casos de uso (fonte editável, draw.io): [`docs/modelagem/casos-de-uso/Diagrama de caso de uso gest escolar`](<docs/modelagem/casos-de-uso/Diagrama de caso de uso gest escolar>)
- Diagrama de classes: [`docs/modelagem/classes/diagrama-classes.docx.pdf`](docs/modelagem/classes/diagrama-classes.docx.pdf)
- Imagem do diagrama de classes: [`docs/modelagem/classes/diagrama_classesv2.jpg`](docs/modelagem/classes/diagrama_classesv2.jpg)
- Contrato inicial da API: [`docs/API/Contrato Inicial da API - Proj Web.docx.pdf`](<docs/API/Contrato Inicial da API - Proj Web.docx.pdf>)
- Plano de integração externa (ViaCEP): [`docs/API/Plano de Integração Externa - Proj Web.docx.pdf`](<docs/API/Plano de Integração Externa - Proj Web.docx.pdf>)
- Planejamento do projeto: [`docs/planejamento/Planejamento - Proj Web.docx.pdf`](<docs/planejamento/Planejamento - Proj Web.docx.pdf>)

### Referências

- Django Software Foundation. Documentação do Django. Disponível em: <https://docs.djangoproject.com/>.
- ViaCEP. Webservice gratuito de consulta de CEP. Disponível em: <https://viacep.com.br/>.

### Contato

Dúvidas sobre o projeto: joao.mperes@sempreceub.com, joaog.torres@sempreceub.com, leonardo.huard@sempreceub.com

**Agradecimentos:**
