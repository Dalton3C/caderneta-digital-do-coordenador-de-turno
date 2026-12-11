# Caderneta Digital do Coordenador de Turno

Projecto integrador de Engenharia de Software I (ISPTEC, 2026/2027).

- **Turma:** EIN5_M3
- **Grupo:** G[X]
- **Membros:** Dalton da Costa (20231175, @Dalton3C), Rodolf Gouveia (20210247, @Andadeuane221)
- **Repositório:** https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno
- **Quadro Kanban:** https://github.com/users/Dalton3C/projects/1
- **Aplicação publicada:** https://caderneta-digital-do-coordenador-de.vercel.app
- **Documentos:** [processo.md](processo.md) · [registo de IA](docs/ia.md) · [sprints](sprints/) · [evidencias](docs/evidencias/)

## 1. Documentação Técnica (Como Executar)

### Requisitos
- Git
- Python 3.12+ (versão usada no CI)
- Node.js e npm (apenas para recompilar o CSS do Tailwind)

### Instalação Local
```bash
# 1. Clonar o repositório
git clone https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno.git
cd caderneta-digital-do-coordenador-de-turno

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1

# 3. Instalar dependências
pip install -r requirements-dev.txt

# 4. Configurar o ambiente
cp .env.example .env               # Windows: copy .env.example .env

# 5. Criar a base de dados e popular com dados fictícios
alembic upgrade head
python -m scripts.seed

# 6. Arrancar a aplicação
uvicorn app.main:app --reload
```
A aplicação estará disponível em `http://127.0.0.1:8000`.

### Contas de Teste (Dados Fictícios)
- **Administrador:** `admin@caderneta.example` | **Senha:** `Demo#2026`
- **Coordenador:** `coordenador@caderneta.example` | **Senha:** `Demo#2026`
- **Professor:** `professor@caderneta.example` | **Senha:** `Demo#2026`

### Alterar os Estilos (Tailwind CSS)
```bash
npm install
npm run css:build
```

## 2. Manual do Utilizador

- **Autenticação e Perfis:** O sistema exige login por palavra-passe. Cada utilizador tem um perfil (Admin, Coordenador, Professor) que dita o que pode ver e fazer.
- **Dashboard:** Após o login, o utilizador é recebido por um painel central com atalhos para os módulos principais.
- **Gestão de Turmas e Alunos:** O Administrador pode gerir turmas (criar/editar). Coordenadores e Professores podem consultar as turmas e pesquisar alunos, acedendo ao perfil individual de cada um.
- **Registo de Ocorrências:** Qualquer utilizador pode registar uma ocorrência, associando-lhe um ou vários alunos (relação N:N).
- **Medidas Aplicadas:** O Coordenador pode registar medidas disciplinares (ex: suspensão) diretamente na página de detalhe da ocorrência.
- **Histórico do Aluno:** Na página de perfil do aluno, é apresentada uma linha temporal com todas as ocorrências em que esteve envolvido e as medidas aplicadas.
- **Segurança e Privacidade:** Um Professor só consegue ver as ocorrências que ele próprio registou. Coordenadores e Admins vêem todas.

## 3. Relatório de Testes

A aplicação possui uma suite de testes automatizados (usando `pytest`) que garante a integridade do sistema:
- **Autenticação:** Testes de login válido, senha errada, utilizador inativo, logout e proteção CSRF.
- **Permissões:** Testes de acesso a rotas protegidas (ex: garantir que o Professor recebe 403 na área de Admin).
- **Estrutura e Alunos:** Testes de criação, validação de números de processo duplicados e edição.
- **Ocorrências e Medidas:** Testes à relação N:N e à aplicação de medidas.
- **CI (Integração Contínua):** O GitHub Actions corre o `ruff` e o `pytest` em cada Pull Request.
*(Para correr os testes localmente: `pytest -v`)*
