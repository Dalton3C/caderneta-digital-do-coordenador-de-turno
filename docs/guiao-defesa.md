# Guião de Defesa

**Duração Estimada:** 10-15 minutos
**Ferramentas:** Apresentação (Slides/PowerPoint) + Demonstração da App ao Vivo.

## Estrutura da Apresentação
### 1. Introdução (1 min - Rodolf)
*   Apresentação da equipa.
*   O problema: O coordenador de turno gere ocorrências e alunos em papel, o que causa perda de dados e falta de histórico.
*   A solução: A Caderneta Digital.

### 2. Processo e Ferramentas (3 min - Dalton)
*   Como aplicámos o **Scrum** (sprints, dailies) e o **Kanban** (GitHub Projects, limites de WIP).
*   O fluxo de Git: branches, PRs, revisões cruzadas e o CI a correr `ruff` e `pytest` (mostrar um PR no GitHub).
*   Decisões Arquiteturais (mostrar rapidamente o `docs/decisoes.md`): Porquê FastAPI? Porquê SQLite/Supabase? Porquê autenticação própria (explicar o CSRF).

### 3. Demonstração da Aplicação (5 min - Rodolf)
*   **Login:** Mostrar a página inicial e explicar o Dashboard.
*   **Gestão de Turmas/Alunos:** Criar uma turma, criar um aluno e associá-lo. Mostrar o perfil do aluno.
*   **Ocorrências:** Registar uma ocorrência associando 2 alunos (explicar a relação N:N).
*   **Medidas:** Aplicar uma medida e alterar o seu estado.
*   **Permissões:** Fazer login como professor e mostrar que só vê a sua própria ocorrência (Segurança).

### 4. Qualidade e Conclusão (2 min - Dalton)
*   Mostrar as **Auditorias de Acessibilidade e Usabilidade** (`docs/auditorias.md`).
*   Mostrar a suite de testes (ex: 47 passed).
*   Conclusão: O que funcionou bem e o que podia ser melhorado (evolução para Supabase/PostgreSQL e módulo de relatórios).

---

## Perguntas Prováveis do Júri (E como responder)
**1. Porque escolheram FastAPI em vez de Django ou Flask?**
*R:* *"O FastAPI é moderno, nativo em async, tem validação automática de dados com Pydantic e gera documentação automática (Swagger). O Django era demasiado pesado para as nossas necessidades."*

**2. Como garantem a segurança da aplicação?**
*R:* *"Temos autenticação com hash bcrypt, proteção contra ataques CSRF através de um middleware customizado, cookies HttpOnly assinados e verificação de permissões em todas as rotas (require_role). Os dados são fictícios cumprindo a Lei 22/11."*

**3. O que é o WIP? Como o aplicaram?**
*R:* *"É o limite de Trabalho em Progresso. No Kanban, definimos que não podíamos ter mais de 3 tarefas em execução simultânea. Isso forçou-nos a terminar o que começávamos e evitou o multitasking."*

**4. Como usaram a IA?**
*R:* *"Usámo-la como copiloto para estruturar documentação, gerar templates e diagnosticar erros de CI. Tudo foi validado nas fontes oficiais e testado localmente, como está registado no `docs/ia.md`."*
