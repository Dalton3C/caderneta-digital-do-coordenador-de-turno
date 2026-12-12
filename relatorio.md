# Relatório do Projeto: Caderneta Digital do Coordenador de Turno

**Instituição:** ISPTEC  
**Disciplina:** Engenharia de Software I 
**Turma:** EIN5_M3  
**Grupo:** 12  
**Membros:** Dalton Costa (20231175) e Rodolf Ommar Quimuanga Gouveia (20210247)  
**Aplicação Publicada:** [https://caderneta-digital-do-coordenador-de.vercel.app](https://caderneta-digital-do-coordenador-de.vercel.app)  
**Repositório:** [https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno)  

---

## 1. Introdução e Objetivos

### 1.1 Contextualização
O projeto "Caderneta Digital" foi desenvolvido no âmbito da unidade curricular de Engenharia de Software I. O desafio consistiu em criar uma aplicação web centralizada para os Coordenadores de Turno do ensino técnico-profissional, substituindo a gestão manual de ocorrências, alunos e medidas disciplinares (que gerava perda de dados e falta de histórico) por uma solução digital segura.

### 1.2 Objetivo do Produto (Product Goal)
Centralizar a gestão do coordenador de turno numa única aplicação web, eliminando a dispersão por cadernos e folhas de cálculo. A aplicação deve permitir registar ocorrências disciplinares complexas (com múltiplos alunos e testemunhas), acompanhar as medidas aplicadas e consultar o histórico dos alunos de forma rápida, segura e acessível.

---

## 2. Parte I: Compreender o Scrum e o Kanban (Actividades 1 a 8)

### 2.1 Valores do Grupo (Act. 1)
| Valor do Manifesto | Decisão concreta do grupo | O que continua a ter valor |
|---|---|---|
| **Indivíduos e interações** | Quando um de nós fica bloqueado, avisa o colega por WhatsApp. Cada PR é revisto pelo colega. | A Definição de Pronto (DoD) e a revisão obrigatória nos PRs. |
| **Software funcional** | No fim de cada sprint existe um Incremento que cumpre a DoD e corre localmente, marcado com a etiqueta `sprint-N`. | Os documentos exigidos (requisitos, UML, relatório de testes). |
| **Colaboração com o cliente** | No fim de cada sprint enviamos a demonstração ao coordenador. Quando não há retorno, o PO representa o cliente. | O enunciado e o produto mínimo. |
| **Responder a mudanças** | Ajustamos o escopo se houver bloqueios. O Sprint Goal mantém-se; o âmbito renegocia-se. | O plano de 5 sprints e a data de entrega. |

### 2.2 Responsabilidades e Equipa (Act. 2)
| Membro | Responsabilidade | Tarefas no Projeto |
|---|---|---|
| **Dalton** | Scrum Master e Developer | Facilitou eventos, garantiu o cumprimento do Scrum, vigiou o WIP e focou-se na autenticação e ocorrências. |
| **Rodolf** | Product Owner e Developer | Definiu o Product Goal, escreveu as issues, ordenou o backlog, assumiu o caminho crítico em imprevistos e focou-se em docs, UI e alunos. |
*Nota:* O Guia usa *accountabilities* (responsabilidades) e não papéis. Numa equipa de 2 pessoas, ambos são Developers e acumulam funções sem hierarquia.

### 2.3 Eventos Adaptados (Act. 3)
| Evento | Guia (Sprint de 1 mês) | Nossa Duração (Sprint de 4 dias) | O que sai do evento |
|---|---|---|---|
| **Planeamento** | 8 h | 45 min (Dia 1) | Sprint Goal e issues no `sprint-N.md`. |
| **Daily** | 15 min | Escrita, até 10 min | 3 linhas por membro no `sprint-N.md`. |
| **Revisão** | 4 h | 30 min (Dia 4) | Demonstração e PO valida o Incremento. |
| **Retrospectiva**| 3 h | 20 min (Dia 4) | Melhorias e atualização do "Desafio a vigiar". |

### 2.4 Artefactos e Definição de Pronto (Act. 4)
*   **Definição de Pronto (DoD):** Código funcional; Critérios de aceitação cumpridos; PR aprovado pelo colega; Testes e CI verdes; Dados fictícios; Documentação atualizada.
*   **Compromissos:** Backlog ↔ Product Goal; Sprint Backlog ↔ Sprint Goal; Incremento ↔ DoD.
*   **Item que falha a DoD:** Não conta como Incremento e volta ao Product Backlog. *(Exemplo: A issue #11 não cumpriu a DoD na Sprint 1 e transitou).*

### 2.5 Regras do Quadro e WIP (Act. 5)
*   **Fluxo:** Ready -> In Progress -> In Review -> Done.
*   **WIP (Work In Progress):** Máximo de 3 itens em execução e 2 em revisão. Regra de ouro: "Ajudar os colegas vem primeiro" (rever PRs alheios antes de puxar novos itens).

### 2.6 Desafio a Vigiar (Act. 6)
*   **Fundamentação (Ahmad, Markkula & Oivo, 2013):** O estudo indica que a adoção de métodos ágeis traz maior satisfação e adaptação, mas exige comunicação intensa e um ritmo sustentável.
*   **Desafio escolhido:** Dependência de hardware/infraestrutura e imprevistos pessoais.
*   **Ação:** "Revezamento no caminho crítico". Se um membro ficar inoperacional, o outro assume a issue prioritária imediatamente (ocorreu na Sprint 3 e 4).

### 2.7 Scrum e Kanban (Act. 7)
Usamos o Scrum para dar ritmo (sprints e eventos) e o Kanban no GitHub Projects para visualizar o fluxo. O WIP impede o multitasking, e o quadro mostra gargalos (ex: muitos itens em Review).

### 2.8 Uso da Inteligência Artificial (Act. 8)
*   **Pergunta à IA:** *"Qual é o propósito do Sprint Planning?"*
*   **Resposta da IA:** *"Serve para definir o que será feito na sprint e dura até 8 horas."*
*   **Verificação no Scrum Guide (2020):** A IA foi incompleta. O Guia define 3 tópicos obrigatórios: *Why* (valor), *What* (itens) e *How* (trabalho). Adaptámos os nossos planeamentos para responder a estes três pontos. Todas as utilizações de IA estão registadas em `docs/ia.md`.

---

## 3. Parte II: Desenvolvimento e Execução (Actividades 9 a 13)

### Sprint 1 (24/11 a 27/11) - Fundações e Processo
*   **Sprint Goal:** Configurar o repositório, o processo e o esqueleto da app.
*   **O que foi entregue:** Esqueleto FastAPI (#9), Ligação à BD e Migração (#10), e documentação estrutural (ADRs #8, Requisitos #5).
*   **Métricas e Fluxo:** 5 issues concluídas. CI a falhar no início (#9) mas corrigido. O Login (#11) não cumpriu a DoD (transitou).
*   **PRs em destaque:** [PR #57](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/57) (Esqueleto).
*   **Evidências:** `docs/evidencias/sprint-1/d4-quadro-fim-sprint.png`

### Sprint 2 (28/11 a 01/12) - Autenticação, Layout e Turmas
*   **Sprint Goal:** Autenticação funcional, layout acessível e estrutura de turmas.
*   **O que foi entregue:** Login com sessão (#11), Controlo de Acesso e página 403 (#19), Layout base Tailwind (#23), Estrutura Académica (#21).
*   **Métricas e Fluxo:** 8 issues concluídas. 23h entregues (100% da capacidade). O CI apanhou erros críticos (README apagado, falta de CSS na 403).
*   **PRs em destaque:** [PR #64](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/64) (Login com revisão de código a pedir alterações) e [PR #72](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/72) (Estrutura).
*   **Evidências:** `docs/evidencias/sprint-2/d4-app-turmas.png`

### Sprint 3 (02/12 a 05/12) - Alunos e Ocorrências N:N
*   **Sprint Goal:** Gestão de alunos, ocorrências com múltiplos alunos e medidas.
*   **O que foi entregue:** Proteção CSRF (#24), CRUD de Alunos (#22), Ocorrências N:N (#26), Lista de Ocorrências (#28), Medidas (#29).
*   **Métricas e Fluxo:** 6 issues de código + 2 de documentação. O Dalton teve uma falha de energia no bairro (impedimento grave registado no `sprint-3.md`), e o Rodolf assumiu o código crítico (#26).
*   **PRs em destaque:** [PR #89](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/89) (Ocorrências) e [PR #84](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/84) (CSRF).
*   **Evidências:** `docs/evidencias/sprint-3/d4-medidas-form.png`

### Sprint 4 (06/12 a 09/12) - Conclusão do MVP e Auditorias
*   **Sprint Goal:** Fechar o MVP (Histórico e Permissões) e auditorias.
*   **O que foi entregue:** Histórico do Aluno (#34), Permissões de Ocorrências (#31), Auditorias WCAG/Nielsen (#39, #40), Protótipos (#18) e README (#43).
*   **Métricas e Fluxo:** MVP 100% concluído 1 dia antes do fim. A UI foi massivamente melhorada (navegação, botões, dashboard).
*   **PRs em destaque:** [PR #99](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/99) (Histórico) e [PR #100](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/100) (Fecho e README).
*   **Evidências:** `docs/evidencias/sprint-4/d4-historico-aluno.png`

### Sprint 5 (10/12 a 13/12) - Publicação e Defesa
*   **Sprint Goal:** Publicação online e preparação da entrega.
*   **O que foi entregue:** Deploy no Vercel + Supabase (#41), Painel Admin e CRUDs completos (#20), Reflexão Final (#45) e Guião de Defesa (#46).
*   **Métricas e Fluxo:** 5 PRs finais. Foco total em qualidade e estabilidade. A app está online e funcional.
*   **PRs em destaque:** [PR #105](https://github.com/Dalton3C/caderneta-digital-do-coordenador-de-turno/pull/105) (Sincronização e Deploy).
*   **Evidências:** `docs/evidencias/sprint-5/d2-vercel-online.png`

---

## 4. O Produto Final (MVP)

A aplicação está publicada em: **[https://caderneta-digital-do-coordenador-de.vercel.app](https://caderneta-digital-do-coordenador-de.vercel.app)**

**Entregáveis Obrigatórios Concluídos:**
1.  **Documento de Requisitos:** Atores, RF, RNF, Histórias (em `docs/requisitos.md`).
2.  **Diagramas UML:** Casos de Uso (`docs/uml/casos-de-uso.md`) e Modelo de Dados (`docs/modelo-dados.md`).
3.  **Modelo de Dados:** Implementado no PostgreSQL do Supabase (diagrama em Mermaid).
4.  **Protótipo:** Documento com wireframes (`docs/prototipo.md`).
5.  **Repositório GitHub:** Com proteção da `main`, CI e revisões.
6.  **Quadro Kanban:** GitHub Projects ativo.
7.  **Registo das Sprints:** Ficheiros 1 a 5 em `sprints/`.
8.  **Aplicação Funcional:** Online e testada.
9.  **README:** Com documentação técnica, manual e relatório de testes.

---

## 5. Conclusão e Reflexão Final (Act. 14)

A nossa maior conquista foi a evolução de uma equipa que, na Sprint 1, perdeu um dia a configurar ferramentas e sofreu com imprevistos, para uma equipa na Sprint 4 e 5 que antecipa riscos e entrega o MVP com um dia de antecedência. 

**O que funcionou bem:** O uso do GitHub Actions (CI) foi o "salva-vidas" do projeto. Apanhou erros de sintaxe, falhas de lógica e protegeu a `main`. O Kanban no GitHub Projects com limite de WIP forçou-nos a terminar tarefas antes de começar novas. A documentação (ADRs e Requisitos) foi essencial para a defesa.

**O uso da IA:** A IA foi excelente para gerar templates repetitivos (CRUDs) e diagnosticar erros de deploy, mas exigiu rigor. A regra de ouro foi sempre: *"Ler a documentação oficial e testar localmente"*.

**Desafios Superados:** O maior desafio não foi técnico, foi humano. A gestão de imprevistos (falta de energia, hardware) testou a nossa resiliência. Aprendemos que a comunicação constante e a assunção de responsabilidades são o que separa uma equipa que falha de uma equipa que entrega.

---

## 6. Referências (ABNT NBR 6023)

*   AHMAD, M. O.; MARKKULA, J.; OIVO, M. **Kanban in software engineering: A systematic mapping study**. Journal of Systems and Software, v. 96, p. 1-20, 2014.
*   BECK, K. et al. **Manifesto for Agile Software Development**. 2001. Disponível em: <https://agilemanifesto.org/>.
*   NIELSEN, J. **10 Usability Heuristics for User Interface Design**. Nielsen Norman Group, 1994.
*   SCHWABER, K.; SUTHERLAND, J. **The Scrum Guide**. 2020. Disponível em: <https://scrumguides.org/>.
*   SOMMERVILLE, I. **Software Engineering**. 10. ed. Harlow: Pearson, 2016.
*   W3C. **Web Content Accessibility Guidelines (WCAG) 2.2**. 2023. Disponível em: <https://www.w3.org/TR/WCAG22/>.

---

## Anexo I: Matriz de Testes Manuais (Final)

| Rota / Funcionalidade | Admin | Coordenador | Professor | Anónimo |
| :--- | :--- | :--- | :--- | :--- |
| `/login` | 200 | 200 | 200 | 200 |
| `/` (Dashboard) | 200 | 200 | 200 | 303 (p/ login) |
| `/admin/painel` | 200 | 403 | 403 | 303 (p/ login) |
| `/turmas` (Ver) | 200 | 200 | 200 | 303 (p/ login) |
| `/turmas/nova` (Criar) | 200 | 403 | 403 | 303 (p/ login) |
| `/turmas/{id}/apagar` | 303 (Apaga) | 403 | 403 | 303 (p/ login) |
| `/alunos` (Ver e Pesquisar)| 200 | 200 | 200 | 303 (p/ login) |
| `/alunos/novo` (Criar) | 200 | 200 | 403 | 303 (p/ login) |
| `/alunos/{id}/alternar` | 303 (Muda) | 303 (Muda) | 403 | 303 (p/ login) |
| `/ocorrencias` (Lista) | 200 (Todas) | 200 (Todas) | 200 (Só as suas) | 303 (p/ login) |
| `/ocorrencias/nova` | 200 | 200 | 200 | 303 (p/ login) |
| `/ocorrencias/{id}` | 200 | 200 | 200 (Só as suas)| 303 (p/ login) |
| `/ocorrencias/{id}/apagar` | 303 (Apaga) | 303 (Apaga) | 403 | 303 (p/ login) |
| `/ocorrencias/{id}/medidas` | 200 | 200 | 403 | 303 (p/ login) |
