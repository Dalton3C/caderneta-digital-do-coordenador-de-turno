<div style="text-align: center; margin-top: 50px;">
  <h1>INSTITUTO SUPERIOR POLITÉCNICO DE TECNOLOGIAS E CIÊNCIAS (ISPTEC)</h1>
  <h2>DEPARTAMENTO DE ENGENHARIAS E TECNOLOGIAS</h2>
  <h3>CURSO DE ENGENHARIA INFORMÁTICA</h3>
  <br><br><br><br>
  <h1>RELATÓRIO DE PROJETO PRÁTICO</h1>
  <h2>SISTEMA DE GESTÃO DE OCORRÊNCIAS: CADERNETA DIGITAL</h2>
  <br><br>
  <p>Trabalho elaborado para a avaliação da disciplina de Engenharia de Software I.</p>
  <br><br><br>
  <p><strong>Turma:</strong> EIN5_M3 | <strong>Grupo:</strong> 12</p>
  <p><strong>Estudantes:</strong> Dalton da Costa (20231175) e Rodolf Gouveia (20210247)</p>
  <p><strong>Docente:</strong> Eng. Judson Paiva</p>
  <br><br><br>
  <p><strong>Repositório GitHub:</strong> https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno</p>
  <p><strong>Quadro Kanban:</strong> https://github.com/users/Dalton3C/projects/1</p>
  <p><strong>Aplicação Publicada:</strong> https://caderneta-digital-do-coordenador-de.vercel.app</p>
  <br><br><br>
  <p>Luanda</p>
  <p>2026</p>
</div>

<div style="page-break-after: always;"></div>

## ÍNDICE

1. [INTRODUÇÃO](#1-introdução)<br>
2. [OBJECTIVOS](#2-objectivos)<br>
&nbsp;&nbsp;&nbsp;&nbsp;2.1. [Objectivos do Produto](#21-objectivos-do-produto)<br>
&nbsp;&nbsp;&nbsp;&nbsp;2.2. [Objectivos do Processo](#22-objectivos-do-processo)<br>
3. [PARTE I: ACTIVIDADES 1 A 8](#3-parte-i-actividades-1-a-8)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.1. [Act. 1: Valores do Grupo](#31-act-1-valores-do-grupo)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.2. [Act. 2: Equipa e Responsabilidades](#32-act-2-equipa-e-responsabilidades)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.3. [Act. 3: Eventos Adaptados](#33-act-3-eventos-adaptados)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.4. [Act. 4: Artefactos e Definição de Pronto](#34-act-4-artefactos-e-definição-de-pronto)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.5. [Act. 5: Regras do Quadro Kanban](#35-act-5-regras-do-quadro-kanban)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.6. [Act. 6: Desafio a Vigiar](#36-act-6-desafio-a-vigiar)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.7. [Act. 7: Integração Scrum e Kanban](#37-act-7-integração-scrum-e-kanban)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.8. [Act. 8: Verificação de IA](#38-act-8-verificação-de-ia)<br>
4. [PARTE II: ACTIVIDADES 9 A 13](#4-parte-ii-actividades-9-a-13)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.1. [Act. 9 a 11: Repositório, Requisitos e Revisões](#41-act-9-a-11-repositório-requisitos-e-revisões)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.2. [Sprint 1 (Semanas 1 e 2)](#42-sprint-1-semanas-1-e-2)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.3. [Sprint 2 (Semanas 3 e 4)](#43-sprint-2-semanas-3-e-4)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.4. [Sprint 3 (Semanas 5 e 6)](#44-sprint-3-semanas-5-e-6)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.5. [Sprint 4 (Semanas 7 e 8)](#45-sprint-4-semanas-7-e-8)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.6. [Sprint 5 (Semanas 9 e 10)](#46-sprint-5-semanas-9-e-10)<br>
5. [O PRODUTO: ENTREGÁVEIS](#5-o-produto-entregáveis)<br>
6. [CONCLUSÃO: REFLEXÃO FINAL (ACT. 14)](#6-conclusão-reflexão-final-act-14)<br>
7. [REFERÊNCIAS E USO DE IA](#7-referências-e-uso-de-ia)<br>
8. [ANEXOS: EVIDÊNCIAS](#8-anexos-evidências)<br>

<div style="page-break-after: always;"></div>

## 1. INTRODUÇÃO
O problema central que motivou este projeto é a dispersão de informação nas escolas técnico-profissionais. Os coordenadores de turno gerem ocorrências disciplinares, contactos com encarregados e medidas aplicadas usando cadernos e folhas de cálculo, o que resulta em perda de histórico e falta de segurança.

A solução proposta pelo grupo, designada **Caderneta Digital**, é uma aplicação web centralizada (FastAPI + Tailwind) que permite registar ocorrências associando múltiplos alunos, aplicar medidas e consultar o histórico. O sistema funciona com três perfis (Administrador, Coordenador e Professor) e cumpre os requisitos de segurança e proteção de dados (Lei n.º 22/11), utilizando apenas dados fictícios.

## 2. OBJECTIVOS

### 2.1. Objectivos do Produto
*   Desenvolver os 5 módulos do Produto Mínimo Obrigatório (MVP): Autenticação, Turmas/Alunos, Ocorrências (N:N), Medidas e Histórico.
*   Garantir uma interface responsiva (mobile e desktop) e acessível (WCAG 2.2 e Heurísticas de Nielsen).
*   Publicar a aplicação online (Vercel) com a base de dados na cloud (Supabase).

### 2.2. Objectivos do Processo
*   Aplicar o Scrum (sprints de 4 dias, eventos adaptados) e o Kanban (limites de WIP no GitHub Projects).
*   Utilizar o Git e o GitHub para controlo de versões, gestão de branches e revisões cruzadas via Pull Requests.
*   Manter uma Integração Contínua (CI) rigorosa com `ruff` e `pytest` em cada PR.

<div style="page-break-after: always;"></div>

## 3. PARTE I: ACTIVIDADES 1 A 8

### 3.1. Act. 1: Valores do Grupo
*   **Indivíduos e interações:** Avisamos o colega por WhatsApp quando bloqueados e revemos todos os PRs.
*   **Software funcional:** Cada sprint gera um Incremento que cumpre a DoD e é marcado com uma tag.
*   **Colaboração com o cliente:** O PO representa o coordenador quando não há retorno nas demos.
*   **Responder a mudanças:** Reordenamos o backlog e ajustamos o escopo em dias nublados, mantendo o Sprint Goal.

### 3.2. Act. 2: Equipa e Responsabilidades
A equipa adota o conceito de *accountabilities* (responsabilidades) e não de papéis hierárquicos.
*   **Rodolf:** Product Owner e Developer (gestão do backlog e UI/docs).
*   **Dalton:** Scrum Master e Developer (facilitação, controlo do WIP e backend).

### 3.3. Act. 3: Eventos Adaptados
Sprints de 4 dias reais (simulando 2 semanas).
*   **Planeamento:** 45 min.
*   **Daily:** Escrita no `sprint-N.md` (devido à equipa de 2 pessoas).
*   **Revisão e Retrospectiva:** 50 min combinados no último dia.

### 3.4. Act. 4: Artefactos e Definição de Pronto
*   **Product Goal:** Centralizar a gestão do coordenador de turno.
*   **DoD:** Código funcional, PR aprovado, testes e CI verdes, sem dados reais, documentação atualizada, acessibilidade verificada.
*   *Nota:* Um item que falha a DoD volta ao Product Backlog (como aconteceu com o Login na Sprint 1).

### 3.5. Act. 5: Regras do Quadro Kanban
O fluxo é: `Ready` -> `In Progress` -> `In Review` -> `Done`.
Adotámos limites de WIP (máx. 3 em execução, 2 em revisão) e a regra "ajudar os colegas vem primeiro" (rever PRs alheios antes de puxar novas tarefas).

### 3.6. Act. 6: Desafio a Vigiar
*   **Fundamentação (Ahmad et al., 2013):** O estudo indica que a agilidade exige comunicação intensa para superar imprevistos.
*   **Desafio:** Falhas de hardware e energia.
*   **Ação:** "Revezamento no caminho crítico". Quando o Dalton ficou sem energia na Sprint 3, o Rodolf assumiu o código das ocorrências.

### 3.7. Act. 7: Integração Scrum e Kanban
O Scrum dá o ritmo (sprints), o Kanban visualiza o fluxo. A inspeção diária é feita pelo quadro Kanban, que mostra gargalos (ex: itens parados em Review).

### 3.8. Act. 8: Verificação de IA
Pedimos à IA para explicar o Sprint Planning. A IA foi incompleta. Verificámos no Scrum Guide 2020 que o evento exige responder a *Why*, *What* e *How*. Ajustámos os nossos planeamentos para cobrir os três pontos.

<div style="page-break-after: always;"></div>

## 4. PARTE II: ACTIVIDADES 9 A 13

### 4.1. Act. 9 a 11: Repositório, Requisitos e Revisões
*   **Act. 9:** O repositório é público, tem o `README` completo, o quadro Kanban tem a conta `judsonp` com acesso de escrita e as vistas "Lista do produto" e "Sprint atual".
*   **Act. 10:** Documento de requisitos em `docs/requisitos.md` (RF01 a RF13, RN01 a RN03). Os casos de uso e o modelo de dados estão em `docs/uml/casos-de-uso.md` e `docs/modelo-dados.md`.
*   **Act. 11:** Foram abertos 50+ Pull Requests. Todas as revisões foram feitas cruzadamente (ex: PR #64 e #79 com pedidos de alteração e comentários em linhas específicas).

### 4.2. Sprint 1 (Semanas 1 e 2)
*   **Sprint Goal:** Configurar fundações, repositório e BD.
*   **Semana 1:** Criação do esqueleto FastAPI, configuração do quadro Kanban e documentação inicial (ADRs).
*   **Semana 2:** Ligação à base de dados (SQLAlchemy) e finalização dos requisitos.
*   **Review/Retro:** O Login não cumpriu a DoD por falta de testes e transitou. O CI apanhou um erro de sintaxe no PR #57.

### 4.3. Sprint 2 (Semanas 3 e 4)
*   **Sprint Goal:** Autenticação, Layout e Estrutura Académica.
*   **Semana 3:** Implementação do Login com sessão (bcrypt), e página de erro 403.
*   **Semana 4:** Layout base responsivo (Tailwind) e CRUD de Turmas.
*   **Review/Retro:** O CI foi vital para apanhar um PR que apagou o README.

### 4.4. Sprint 3 (Semanas 5 e 6)
*   **Sprint Goal:** Alunos e Ocorrências.
*   **Semana 5:** Proteção CSRF e CRUD de Alunos.
*   **Semana 6:** Ocorrências N:N, Lista de Ocorrências e Medidas.
*   **Review/Retro:** O Dalton sofreu uma falha de energia elétrica. O Rodolf assumiu o código das ocorrências e a equipa entregou tudo com sucesso.

### 4.5. Sprint 4 (Semanas 7 e 8)
*   **Sprint Goal:** Fechar o MVP e Auditorias.
*   **Semana 7:** Histórico do Aluno e Permissões (Professor só vê as suas ocorrências).
*   **Semana 8:** Auditorias de Acessibilidade (WCAG) e Usabilidade (Nielsen), e protótipos.
*   **Review/Retro:** MVP concluído com 1 dia de antecedência.

### 4.6. Sprint 5 (Semanas 9 e 10)
*   **Sprint Goal:** Publicação Online e Defesa.
*   **Semana 9:** Configuração do Supabase (PostgreSQL) e deploy na Vercel. Criação do Painel Admin.
*   **Semana 10:** Correção do driver `psycopg`, finalização do relatório e preparação da defesa.
*   **Review/Retro:** Entrega final do produto.

<div style="page-break-after: always;"></div>

## 5. O PRODUTO: ENTREGÁVEIS

Todos os entregáveis encontram-se no repositório oficial: [https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno)

1.  **Documento de requisitos:** `docs/requisitos.md`
2.  **Diagramas UML:** `docs/uml/casos-de-uso.md` e `docs/modelo-dados.md`
3.  **Modelo de dados:** Implementado no Supabase (diagrama em Mermaid no repositório).
4.  **Protótipo da interface:** `docs/prototipo.md`
5.  **Repositório GitHub:** Com histórico de commits, PRs e CI.
6.  **Quadro de gestão Kanban:** GitHub Projects.
7.  **Registo das sprints:** `sprints/sprint-1.md` até `sprint-5.md`.
8.  **Aplicação funcional:** https://caderneta-digital-do-coordenador-de.vercel.app
9.  **README:** Com documentação técnica, manual e testes.

<div style="page-break-after: always;"></div>

## 6. CONCLUSÃO: REFLEXÃO FINAL (ACT. 14)

A nossa maior conquista foi a evolução na forma como encaramos o desenvolvimento de software. Na Sprint 1, o processo era rígido e perdemos tempo com imprevistos (avaria do computador). Na Sprint 5, a equipa antecipa riscos, divide caminhos críticos e usa o processo ágil para se adaptar, em vez de apenas seguir um plano.

**O que funcionou bem:**
*   **CI (GitHub Actions):** Foi o nosso "salva-vidas". Apanhou erros de sintaxe, falhas de lógica e protegeu a `main`.
*   **Kanban:** O limite de WIP forçou-nos a terminar tarefas antes de começar novas.
*   **Documentação viva:** Os ADRs e Requisitos guiaram-nos durante todo o projeto.

**Desafios Superados:** O maior desafio não foi técnico, foi humano. A gestão de imprevistos (falta de energia, hardware) testou a resiliência. Aprendemos que a comunicação constante e a assunção de responsabilidades são o que separa uma equipa que falha de uma equipa que entrega.

<div style="page-break-after: always;"></div>

## 7. REFERÊNCIAS E USO DE IA

### 7.1. Referências (ABNT NBR 6023)
AHMAD, M. O.; MARKKULA, J.; OIVO, M. **Kanban in software engineering: A systematic mapping study**. Journal of Systems and Software, v. 96, p. 1-20, 2014.

BECK, K. et al. **Manifesto for Agile Software Development**. 2001. Disponível em: <https://agilemanifesto.org/>. Acesso em: 24 nov. 2026.

NIELSEN, J. **10 Usability Heuristics for User Interface Design**. Nielsen Norman Group, 1994. Disponível em: <https://www.nngroup.com/articles/ten-usability-heuristics/>. Acesso em: 20 nov. 2026.

SCHWABER, K.; SUTHERLAND, J. **The Scrum Guide**. 2020. Disponível em: <https://scrumguides.org/>. Acesso em: 24 nov. 2026.

SOMMERVILLE, I. **Software Engineering**. 10. ed. Harlow: Pearson, 2016.

W3C. **Web Content Accessibility Guidelines (WCAG) 2.2**. 2023. Disponível em: <https://www.w3.org/TR/WCAG22/>. Acesso em: 20 nov. 2026.

### 7.2. Declaração de Uso de Inteligência Artificial
A IA foi usada como copiloto para acelerar a criação de templates repetitivos e diagnosticar erros de deploy. Todas as sugestões foram verificadas nas fontes oficiais e testadas localmente. O registo exaustivo (data, ferramenta, finalidade e verificação) está no ficheiro `docs/ia.md` do repositório.

<div style="page-break-after: always;"></div>

## 8. ANEXOS: EVIDÊNCIAS

### Anexo A: Evidências do Scrum e Kanban (Quadros)

**Quadro no fim da Sprint 1:**
<img src="./docs/evidencias/sprint-1/d4-quadro-fim-sprint.png" alt="Quadro Sprint 1" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

**Quadro no fim da Sprint 2:**
<img src="./docs/evidencias/sprint-2/d4-quadro-fim-sprint (2).png" alt="Quadro Sprint 2" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

**Quadro no fim da Sprint 3:**
<img src="./docs/evidencias/sprint-3/d3-quadro.png" alt="Quadro Sprint 3" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

### Anexo B: Evidências de Pull Requests e Revisões

**PR #64 (Revisão de código com pedido de alterações):**
<img src="./docs/evidencias/sprint-2/d2-pr-login-review.png" alt="PR Review" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

**PR #57 (CI Verde e Aprovado):**
<img src="./docs/evidencias/sprint-1/d4-pr57-ci-verde-aprovado.png" alt="CI Verde" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

### Anexo C: Evidências dos Ficheiros das Sprints
*(Os ficheiros `sprint-1.md` a `sprint-5.md` estão disponíveis no repositório e contêm as Dailies, Reviews e Retros).*

### Anexo D: Histórico do Git (Git Log Graph)
<img src="./docs/evidencias/sprint-5/d4-git-log-graph.png" alt="Git Graph" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

### Anexo E: Interface e Aplicação Publicada

**Aplicação na Vercel:**
<img src="./docs/evidencias/sprint-5/d2-vercel-online.png" alt="Vercel" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

**Página de Histórico do Aluno:**
<img src="./docs/evidencias/sprint-4/d4-historico-aluno.png" alt="Historico" style="width: 100%; max-width: 800px; border: 1px solid #ccc; margin-bottom: 20px;" />

### Anexo F: Relatório de Testes Automatizados
```text
========================================= test session starts =========================================
platform win32 -- Python 3.13.1, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\mromm\Documents\developer\Eng Software 1\teste\caderneta-digital-do-coordenador-de-turno
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.16.0, Faker-40.63.0
collected 47 items                                                                                                       

tests\test_alunos.py ....                                                                                          [  8%]
tests\test_auth.py .....                                                                                           [ 19%]
tests\test_estrutura.py .......                                                                                    [ 34%]
tests\test_estrutura_modelos.py ...                                                                                [ 40%]
tests\test_health.py .                                                                                             [ 42%]
tests\test_medidas.py ..                                                                                           [ 46%]
tests\test_novos_cruds.py .........                                                                                [ 65%]
tests\test_ocorrencias.py ........                                                                                 [ 82%]
tests\test_permissoes.py ....                                                                                      [ 91%]
tests\test_utilizador.py ....                                                                                      [100%]

========================================== warnings summary ===========================================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\mromm\Documents\developer\Eng Software 1\teste\caderneta-digital-do-coordenador-de-turno\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=================================== 47 passed, 1 warning in 26.69s ====================================
```