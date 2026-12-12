# Registo de uso de IA

Regras (do enunciado): verificar tudo nas fontes oficiais; indicar ferramenta, finalidade e parte do trabalho; cada membro explica sozinho o que usou.

| Data | Membro | Ferramenta | Finalidade | Parte do trabalho | Verificação na fonte oficial |
|---|---|---|---|---|---|
| 24/11/2026 | Rodolf | Claude | Gerar o roadmap e explicar o Dia 1 | Planeamento do projecto | A confirmar: Scrum Guide 2020, Kanban Guide, GitHub Docs |
| 25/11/2026 | Rodolf | Claude | Explicar a configuração do GitHub Projects, gerar o script de criação das issues e redigir o `sprint-1.md` | Configuração do quadro e registo da Sprint 1 | Verificado no quadro e nos GitHub Docs |
| 25/11/2026 | Rodolf | Claude | Estruturar os ADR e sugerir critérios de comparação (Supabase vs Firebase, etc.) | Decisões técnicas (docs/decisoes.md) | Consultados os sites oficiais e documentação do FastAPI |
| 25/11/2026 | Rodolf | Claude | Redigir o Product Goal, Sprint 1 Goal e a DoD | Objectivo do Produto e DoD (processo.md) | Verificado no Scrum Guide 2020 e no enunciado do Lab02 |
| 25/11/2026 | Rodolf | DeepSeek | Estruturar o documento de requisitos, mapear RF/RNF e justificar perfis | Documento de requisitos (docs/requisitos.md) | Verificado no enunciado do Lab02 (páginas 5, 6 e 7) |
| 25/11/2026 | Rodolf | Claude | Estruturar as histórias de utilizador para os módulos 1 e 2 | Histórias de Utilizador (docs/requisitos.md e issues) | Verificado no enunciado do Lab02 (página 8) |
| 29/11/2026 | Rodolf | DeepSeek | Estruturação do layout base, identificação do bug na chave da sessão e sugestão de comentários | Layout Base (#23), PR #66 e revisão do PR #11 | Verificado nas WCAG 2.2 e na documentação do Jinja2/FastAPI |
| 29/11/2026 | Rodolf | DeepSeek | Redação do rascunho do planeamento da Sprint 2 e regras de WIP | sprints/sprint-2.md | Verificado no Scrum Guide e Kanban Guide |
| 29/11/2026 | Rodolf | DeepSeek | Diagnóstico do problema do Tailwind e correção do `tailwind.config.js` | Interface/Layout (#23) | Verificado no browser e na documentação do Tailwind |
| 30/11/2026 | Rodolf | DeepSeek | Diagnóstico da falha nos testes de login (MOCK_USERS), proposta de correção do `auth.py` e alteração do status do logout | Testes de Autenticação (#11) | Verificado com o `pytest` e na documentação oficial do FastAPI |
| 30/11/2026 | Rodolf | Claude | Gerar o código Mermaid dos casos de uso, do modelo de dados e dos estados | docs/uml/casos-de-uso.md e docs/modelo-dados.md | Comparado e verificado com o enunciado, `docs/requisitos.md` e `app/models/` |
| 30/11/2026 | Rodolf | Claude | Propor o código da estrutura académica (modelos, rotas, macros, mensagens flash, testes) | Estrutura académica, PR #72 (#21) | Executado `ruff` e `pytest`; documentação do SQLAlchemy, do Alembic e do FastAPI |
| 30/11/2026 | Rodolf | Claude | Diagnosticar o PR #73 com commits de outra issue e indicar `git rebase --onto` | Correcção do PR #73 (#14) | Documentação do Git (`git-rebase`); `gh pr diff --name-only` confirmou só o ficheiro do diagrama |
| 01/12/2026 | Rodolf | DeepSeek | Redação das histórias de utilizador para os módulos 3 a 5 e justificação da ordem do backlog | Histórias de Utilizador (docs/requisitos.md) | Verificado no enunciado do Lab02 (páginas 5 e 8) e nas dependências entre issues do quadro |
| 01/12/2026 | Rodolf | Claude | Analisar o estado do repositório e do quadro e propor o plano do dia 4 | `sprints/sprint-2.md` | Comparado com `git log`, `gh` e o export do quadro |
| 02/12/2026 | Rodolf | Claude | Propor o código do CRUD de alunos (modelo, rotas, templates, testes) e diagnosticar o erro de conversão de data no SQLite | Gestão de Alunos (#22) | Executado `ruff` e `pytest`; documentação do SQLAlchemy e do FastAPI |
| 02/12/2026 | Rodolf | Claude | Analisar o estado da Sprint 3 e preparar as evidências do dia 1 | `sprints/sprint-3.md` e `docs/evidencias/` | Verificado com o `git log` e o quadro Kanban |
| 04/12/2026 | Rodolf | DeepSeek | Estruturar a secção "Desafio a vigiar" com base no artigo de Ahmad et al. (2013) e atualizar a daily | processo.md e sprints/sprint-3.md (#15) | Verificado no artigo original e no Scrum Guide 2020 |
| 04/12/2026 | Rodolf | DeepSeek | Propor os modelos SQLAlchemy N:N, rotas, formulário HTML e testes para o registo de ocorrências | Ocorrências N:N (#26) | Executado `ruff` e `pytest` |
| 04/12/2026 | Rodolf | Claude | Criar rotas, templates e testes para a lista e detalhe de ocorrências (com filtros) | Lista de Ocorrências (#28) | Executado `ruff` e `pytest` |
| 05/12/2026 | Rodolf | Claude | Criar modelo de Medida (FK composta), rota POST, interface no detalhe da ocorrência e testes de permissão | Registo de Medidas (#29) | Executado `ruff` e `pytest`; verificado na documentação do SQLAlchemy |
| 08/12/2026 | Rodolf | DeepSeek | Correção de bugs visuais (alinhamento, erros duplicados), criação dos wireframes e auditorias (WCAG/Nielsen), e expansão da US02 (editar turma, ver perfil do aluno) | Protótipo, Auditorias e UI (#18, #39, #40, #54) | Verificado nas WCAG 2.2 e Heurísticas de Nielsen |
| 08/12/2026 | Rodolf | DeepSeek | Corrigir erros de tipagem no VS Code, criar o dashboard e a barra de navegação | UI e Navegação (#34) | Verificado no browser e com `pytest` |
| 09/12/2026 | Rodolf | DeepSeek | Criar os links de navegação entre ocorrências, alunos e turmas, e implementar botões de voltar dinâmicos | UI/UX (#34, #54) | Verificado no browser e nas Heurísticas de Nielsen |
| 09/12/2026 | Rodolf | DeepSeek | Criar o seed de ocorrências e medidas fictícias e escrever as regras de uso de IA no `processo.md` | Seed (#32) e processo.md | Verificado a correr a app localmente |
| 10/12/2026 | Rodolf | DeepSeek | Correção de CSS e estilos dos botões, e criação do Painel de Administração | UI e Admin (#20) | Verificado com `npm run css:build` e no browser |
| 11/12/2026 | Rodolf | DeepSeek | Criação do Painel Admin, rotas de apagar (com tratamento de IntegrityError) e gestão de medidas, com testes automatizados | CRUDs e Testes (#20, #54, #34) | Verificado com `pytest` e `ruff` |
| 11/12/2026 | Rodolf | DeepSeek | Elaboração da reflexão final, guião de defesa e preparação da configuração do `vercel.json` e `pyproject.toml` | Defesa e Deploy (#45, #46, #41) | Verificado com as regras do ISPTEC e documentação da Vercel |
| 11/12/2026 | Rodolf | DeepSeek | Diagnóstico do erro de ligação ao Supabase (`getaddrinfo failed` e `password authentication failed`) e configuração do driver `psycopg` na Vercel | Publicação Online (#41) | Verificado na documentação oficial do Supabase (Pooler) e da Vercel |
| 12/12/2026 | Rodolf | Claude | Estruturação do relatório final (10 partes), matriz de testes manuais e redação da verificação de IA (Act. 8) | Relatório (relatorio.md) e reflexão (docs/reflexao.md) | Verificado com o Scrum Guide 2020 e cruzamento de dados do Git/GitHub (PRs e commits) |
| 12/12/2026 | Rodolf | Claude | Apoio na análise dos logs do clone limpo (Script B) para a secção de relatório de testes | Relatório (relatorio.md) | Verificado a correr o `pytest` e `alembic` localmente |
| 13/12/2026 | Rodolf | DeepSeek | Formatação final do relatório em ABNT, estruturação do índice automático e correção do problema de renderização das imagens no PDF | Relatório Final (relatorio.md) | Verificado com a norma ABNT NBR 6023 e exportação via browser |
| 13/12/2026 | Rodolf | DeepSeek | Validação das issues de teste e segurança antes do fecho da sprint | Issues #42 e #44 | Verificado no README (secção 3) e no código (csrf.py e security.py) |