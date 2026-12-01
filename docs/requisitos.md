# Documento de Requisitos: Caderneta Digital do Coordenador de Turno

## 1. Actores e Perfis de Utilizador
Com base nos pedidos e nos cenários do enunciado (ex.: o professor que testemunha uma ocorrência; a direcção que pede relatórios), definimos os seguintes perfis de acesso:

| Perfil | Justificação (com base no enunciado) | Permissões Principais |
|---|---|---|
| **Administrador (Direção)** | O cenário menciona que "a direcção pede ao coordenador um resumo das ocorrências". A direção precisa de visão global. | Gerir utilizadores, configurar turnos/cursos/turmas, gerar relatórios globais. |
| **Coordenador de Turno** | É o utilizador principal; o seu papel é gerir ocorrências, contactar encarregados e acompanhar medidas. | Acesso total aos módulos de alunos, ocorrências, medidas e histórico. |
| **Professor / Funcionário** | O cenário menciona que "um professor e um funcionário assistem à discussão". Eles precisam de participar como testemunhas. | Registar ocorrências (como testemunha) e consultar alunos (dados básicos). |

## 2. Requisitos Funcionais (RF)
*Prioridade: [1] Essencial (Produto Mínimo Obrigatório), [2] Importante, [3] Desejável (Sprints futuras).*

| ID | Descrição (mapeada aos pedidos do cliente) | Prioridade |
|---|---|---|
| RF01 | O sistema deve permitir a autenticação por palavra-passe e acesso restrito por perfil. | [1] |
| RF02 | O Administrador gere a estrutura académica (turnos, cursos, classes e turmas) e o Coordenador gere os alunos. | [1] |
| RF03 | O sistema deve permitir o registo de ocorrências escolares. | [1] |
| RF04 | O sistema deve permitir associar vários alunos a uma única ocorrência. | [1] |
| RF05 | O Coordenador deve poder registar as medidas aplicadas e acompanhar o seu cumprimento. | [1] |
| RF06 | O sistema deve permitir consultar o histórico individual de ocorrências de um aluno. | [1] |
| RF07 | O sistema deve permitir registar e associar encarregados de educação aos alunos. | [2] |
| RF08 | O sistema deve permitir descrever detalhadamente os acontecimentos e registar testemunhas. | [2] |
| RF09 | O Coordenador deve poder registar contactos com encarregados de educação. | [2] |
| RF10 | O sistema deve permitir agendar reuniões de acompanhamento. | [3] |
| RF11 | O sistema deve enviar notificações e lembretes. | [3] |
| RF12 | O sistema deve gerar relatórios e indicadores (ex.: ocorrências por turma). | [3] |

## 3. Requisitos Não Funcionais (RNF)

| ID | Categoria | Descrição |
|---|---|---|
| RNF01 | Segurança | Autenticação por palavra-passe e controlo de acessos (cada perfil só vê o que lhe compete). |
| RNF02 | Privacidade | Todos os dados pessoais usados na demo/publicação devem ser fictícios (Lei n.º 22/11). |
| RNF03 | Usabilidade | A interface deve seguir as 10 heurísticas de Nielsen (ex.: mensagens de erro claras, consistência). |
| RNF04 | Acessibilidade | A interface deve cumprir as WCAG 2.2 (contraste, uso exclusivo por teclado, texto alternativo em imagens). |
| RNF05 | Responsividade | A aplicação web deve adaptar-se a ecrãs de computador e de telemóvel. |
| RNF06 | Tecnologia | Backend em Python (FastAPI), Frontend com Tailwind CSS e base de dados relacional. |

## 4. Pedidos Propostos e Rejeitados/Adiados
Para gerir o âmbito do projecto (20 dias reais), alguns pedidos do coordenador foram analisados:
*   **Propostos (MVP):** Autenticação, gestão de turmas/alunos, ocorrências (com múltiplos alunos), medidas e histórico. São os 5 módulos obrigatórios definidos na página 6 do enunciado.
*   **Adiados para Sprints futuras:** Encarregados de educação, reuniões e relatórios. O grupo vai ordená-los e desenvolvê-los se houver tempo.
*   **Simplificados/Rejeitados:** O pedido de "enviar notificações e lembretes" (ex: SMS ou e-mail externo) foi simplificado para **alertas internos no sistema** (dashboard), evitando custos com APIs de terceiros e focando no que é demonstrável localmente.

## 5. Histórias de Utilizador (produto mínimo)

### US01: Autenticação de Utilizadores (Módulo 1, issue #53)
**Como** Coordenador de Turno ou Administrador,
**quero** fazer login com as minhas credenciais (email e palavra-passe),
**para** aceder ao sistema de forma segura e ver apenas as funcionalidades do meu perfil.

**Critérios de Aceitação:**
- [ ] O sistema deve ter uma página de login acessível a utilizadores não autenticados.
- [ ] O formulário deve ter campos para email e palavra-passe, devidamente etiquetados.
- [ ] Se as credenciais estiverem erradas, o sistema deve mostrar uma mensagem de erro clara (sem revelar se o email existe ou não, por segurança).
- [ ] Após o login com sucesso, o utilizador é redirecionado para o dashboard correspondente ao seu perfil.
- [ ] Se um utilizador tentar aceder a uma página sem estar autenticado, é redirecionado para o login.
- [ ] O sistema deve permitir fazer logout.

### US02: Gestão de Turmas e Alunos (Módulo 2, issue #54)
**Como** Coordenador de Turno,
**quero** registar e consultar turmas e os seus respetivos alunos,
**para** organizar a população escolar e preparar o registo de futuras ocorrências.

**Critérios de Aceitação:**
- [ ] O Administrador deve poder criar, editar e listar turmas (nome, ano lectivo, turno, curso e classe); o Coordenador e o Professor consultam-nas.
- [ ] O Coordenador deve poder registar um aluno (nome, número de processo, data de nascimento) e associá-lo a uma turma.
- [ ] A aplicação deve validar se o número de processo do aluno já existe (não permitir duplicados).
- [ ] Deve ser possível consultar a lista de todos os alunos de uma determinada turma.
- [ ] Deve ser possível aceder à página de perfil de um aluno específico.

### US03: Registo de Ocorrências (Módulo 3)
**Como** Coordenador de Turno, **quero** registar uma ocorrência associando vários alunos, **para** documentar um incidente coletivo e registar as testemunhas num único sítio.
**Critérios de Aceitação:**
- [ ] Formulário com data/hora, local, tipo e gravidade.
- [ ] Campo de descrição detalhada dos acontecimentos.
- [ ] Seleção múltipla de alunos (N:N) para associar à ocorrência.
- [ ] Possibilidade de registar intervenientes/testemunhas (professores, funcionários).
- [ ] O sistema guarda quem registou a ocorrência e a data/hora da criação.

### US04: Registo de Medidas (Módulo 4)
**Como** Coordenador de Turno, **quero** aplicar uma medida a um aluno numa ocorrência e acompanhar o seu cumprimento, **para** garantir que a resolução do incidente é monitorizada.
**Critérios de Aceitação:**
- [ ] Adicionar medida (ex: suspensão, advertência) ligada à ocorrência e ao aluno específico (FK composta).
- [ ] Registar a data de aplicação e o prazo (se aplicável).
- [ ] Alterar o estado da medida (pendente, em cumprimento, cumprida).
- [ ] O sistema exibe os lembretes de medidas com prazo a expirar no painel.

### US05: Histórico do Aluno (Módulo 5)
**Como** Coordenador de Turno, **quero** consultar o histórico individual de um aluno, **para** avaliar o seu comportamento ao longo do tempo e fundamentar decisões.
**Critérios de Aceitação:**
- [ ] A página do aluno lista cronologicamente todas as ocorrências em que está envolvido.
- [ ] Para cada ocorrência, mostra as medidas aplicadas e o seu estado.
- [ ] Lista os contactos e reuniões com os encarregados de educação.
- [ ] A página é acessível apenas a utilizadores autenticados (admin/coordenador).

## 6. Justificação da Ordem do Backlog

A ordem do Product Backlog foi definida com base em **dependências técnicas** (o que precisa de existir primeiro) e no **valor para o cliente** (o que desbloqueia o trabalho do coordenador mais depressa):

1.  **Autenticação (#11), controlo de acesso por perfil (#19) e estrutura académica (#21):** São a fundação. Não há ocorrências se não houver alunos e turmas, e não há segurança sem login.
2.  **Gestão de Alunos (#22):** É o pré-requisito direto para as ocorrências.
3.  **Ocorrências (#26):** É o *core* da aplicação (Módulo 3). Sem isto, o coordenador não consegue fazer o seu trabalho principal.
4.  **Medidas (#29):** Depende intrinsecamente da ocorrência (Módulo 4). O valor da ocorrência só é completo quando se regista a consequência.
5.  **Histórico (#34):** Depende de todas as anteriores (Módulo 5). Só faz sentido consultar o histórico quando já existem ocorrências e medidas registadas.
6.  **Encarregados e Reuniões:** Foram colocados mais abaixo porque, embora importantes, o sistema consegue registar incidentes sem eles (ficam para a Sprint 4).
7.  **Relatórios:** Ficam para o fim, pois requerem que todos os dados anteriores já estejam limpos e consistentes na base de dados.