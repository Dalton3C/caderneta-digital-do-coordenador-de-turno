# Registo de uso de IA

Regras (do enunciado): verificar tudo nas fontes oficiais; indicar ferramenta, finalidade e parte do trabalho; cada membro explica sozinho o que usou.

| Data | Ferramenta | Finalidade | Parte do trabalho | Verificação na fonte oficial |
|---|---|---|---|---|
| 24/11/2026 | Claude | Gerar o roadmap e explicar o Dia 1 | Planeamento do projecto | A confirmar: Scrum Guide 2020, Kanban Guide, GitHub Docs |
| 25/11/2026 | Claude | Explicar a configuração do GitHub Projects, gerar o script de criação das issues (GitHub CLI) e redigir o `sprint-1.md` | Configuração do quadro e registo da Sprint 1 | Verificado no quadro e nos GitHub Docs (Projects, iteration fields, views) |
| 25/11/2026 | Claude | Estruturar os ADR (Contexto, Opções, Decisão) e sugerir critérios de comparação para a base de dados (Supabase vs Firebase), frontend (SSR vs SPA) e autenticação (Própria vs Supabase Auth) | Decisões técnicas (docs/decisoes.md) | Consultados os sites oficiais do Supabase (Project Pausing), Firebase (Billing), FastAPI (Security/Templates) e SQLAlchemy, conforme links em docs/decisoes.md |
| 25/11/2026 | Claude | Redigir o Product Goal, o Sprint 1 Goal e a Definição de Pronto (DoD), e estruturar a explicação sobre os compromissos dos artefactos | Objectivo do Produto e DoD (processo.md) | Verificado no Scrum Guide 2020 (secção Scrum Artifacts) e no enunciado do Lab02 (páginas 5 e 8) |
| 25/11/2026 | DeepSeek | Estruturar o documento de requisitos, mapear os pedidos do cliente para RF/RNF e justificar os perfis com base nos cenários | Documento de requisitos (docs/requisitos.md) | Verificado no enunciado do Lab02 (páginas 5, 6 e 7) |
| 25/11/2026 | Claude | Estruturar as histórias de utilizador para os módulos 1 e 2 (Autenticação e Turmas/Alunos) com critérios de aceitação testáveis | Histórias de Utilizador (docs/requisitos.md e issues do GitHub) | Verificado no enunciado do Lab02 (página 8 - Produto mínimo) |
| 29/11/2026 | DeepSeek | Estruturação do layout base acessível (Jinja2 + Tailwind), identificação do bug de integração na chave da sessão (`user_id` vs `user`) e sugestão de comentários para revisão de código | Layout Base (#23), PR #66 e revisão do PR #11 | Verificado nas WCAG 2.2 e na documentação do Jinja2/FastAPI |
| 29/11/2026 | DeepSeek | Redação do rascunho do planeamento da Sprint 2 e regras de WIP | sprints/sprint-2.md | Verificado no Scrum Guide (evento de Planeamento) e Kanban Guide (WIP) |
| 29/11/2026 | DeepSeek | Diagnóstico do problema de layout (Tailwind não compilava as classes), correção do `tailwind.config.js` e criação do `index.html` para herdar o `base.html` | Interface/Layout (#23) | Verificado no browser (barra azul e botão de logout visíveis) e na documentação oficial do Tailwind (configuração do `content`) |