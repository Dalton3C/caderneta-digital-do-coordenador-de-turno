# Sprint 2 (28 Nov–1 Dez 2026; semanas simuladas 3–4)

> **Nota sobre o arranque.** O planeamento foi feito a 29/11 (Dia 2). O Dia 1 (28/11) não teve trabalho registado no GitHub: indisponibilidade de ambos os membros por motivos pessoais.

## Sprint Goal
Autenticação por palavra-passe com acesso por perfil a funcionar, estrutura académica gerida pelo Administrador numa interface responsiva e acessível, e requisitos, casos de uso e modelo de dados fechados para a Sprint 3.

## Planeamento (feito a 29/11/2026)
**Participantes:** Rodolf (PO) e Dalton (SM). **Duração:** 45 min.
**Capacidade:** 3 dias; compromisso = 23,5 h (a Sprint 1 entregou 23 h). 
**WIP:** «In progress» ≤ 3; «In review» ≤ 2.
**Regras novas:** CI verde antes de rever; 2 comentários de linha por PR; um PR por issue; último PR de código às 15h do último dia.

| Ordem | Issue | Título | Resp. | Estim. (h) |
|:-:|:-:|---|---|:-:|
| 1 | #11 | feat: Login e logout com bcrypt e sessão | Dalton | 4 |
| 2 | #23 | feat: Layout base responsivo e formulários acessíveis | Rodolf | 3 |
| 3 | #19 | feat: Controlo de acesso por perfil e página 403 | Dalton | 3 |
| 4 | #21 | feat: Turnos, cursos, classes e turmas | Rodolf | 4 |
| 5 | #7 | docs: Modelo de dados v1 | Dalton | 3 |
| 6 | #14 | docs: Diagrama de casos de uso | Rodolf | 3 |
| 7 | #13 | docs: Histórias dos módulos 3 a 5 e ordem do backlog | Rodolf | 2 |
| 8 | #12 | docs: Regras do quadro e WIP (Act. 5) | Dalton | 1,5 |

**Folga:** #22 Alunos (Rodolf, 4 h); #16 Act. 7 (Dalton, 2,5 h).
**Transitam da Sprint 1:** #7, #11 (e a história US01, #53).
**Reatribuídas:** #14 e #23 de Dalton para Rodolf.

## Daily

### Dia 1 (28/11) — registado a 29/11
- **Rodolf:** Fiz – Sem entregas no GitHub. Vou fazer – Arrancar as correções da Sprint 1 e o planeamento da Sprint 2. Impedimentos – Indisponibilidade pessoal.
- **Dalton:** Fiz – Sem entregas no GitHub. Vou fazer – Começar o #11 (Login). Impedimentos – Indisponibilidade pessoal.

### Dia 2 (29/11) — atualizado no fim do dia
- **Rodolf:** Fiz – Correções da Sprint 1 (PR), planeamento da Sprint 2 (PR), issue #23 (Layout base, index.html e correção do Tailwind) e revisão do PR do Dalton (#11). Vou fazer – Amanhã arranco com a issue #21 (Turnos, cursos e turmas). Impedimentos – O Tailwind não compilava as classes, mas já foi resolvido com o `npm run css:build`. WIP: 0.
- **Dalton:** Fiz – Issue #11 (Login e logout), correção da rota para POST e revisão do PR #66 e do fix do layout. Vou fazer – Amanhã começo a issue #19 (require_role) e o #7 (Modelo de dados). Impedimentos – Nenhum. WIP: 0.

### Dia 3 (30/11)
- **Rodolf:** Fiz – Testes do login e `conftest.py` partilhado, correção do `auth.py` (PR fundido). Conclusão do Diagrama de Casos de Uso (#14, PR #73). Arranque da Estrutura Académica (#21, Draft PR #72). **Apoio à equipa: concluí o Modelo de Dados v1 (#7, PR #74)**. Sem revisões de PRs neste dia. Vou fazer – Aguardar o #19 para fechar o #21; avançar para as Histórias dos módulos 3 a 5 (#13). Impedimentos – O #21 está bloqueado à espera do #19. WIP: 3.
- **Dalton:** Fiz – Revisão do PR #73 (Casos de uso) com 2 comentários de linha. Vou fazer – Arranque do #19 (Controlo de acesso). Impedimentos – Nenhum. WIP: 1.

> **Nota de Transparência:** A issue #11 (Login) foi movida para *Done* no quadro a 29/11 por ação do workflow automático. No entanto, não tinha testes e a implementação ainda estava a usar dados falsos (`MOCK_USERS`). A Definição de Pronto (DoD) só ficou verdadeiramente cumprida a 30/11, após o merge do PR de testes, que adicionou a cobertura e a ligação à base de dados.

### Dia 4 (1/12)
- **Rodolf:** Fiz – PR de correções (#78), histórias dos módulos 3 a 5 (#13), testes da estrutura e integração do `require_role` no #21, culminando no merge do PR #72. Vou fazer – Fecho da sprint (Review, Retro, evidências). Impedimentos – Nenhum. WIP: 1.
- **Dalton:** Fiz – Implementação final do controlo de acesso (#19, PR #79) e correção da página 403. Vou fazer – Rever PRs pendentes e fechar a sprint. Impedimentos – Nenhum. WIP: 1.

### Alterações ao plano durante a sprint (final)
| Issue | Plano original | O que aconteceu | Motivo |
|---|---|---|---|
| #11 | Dalton | Concluída por Rodolf | O código inicial não tinha testes nem ligação à BD real. |
| #21 | Rodolf | Em Draft até ao último dia, mas fundido a 1/12 | Dependia do #19. O merge foi feito após a integração do Dalton. |
| #14, #7 | Dalton | Concluídas por Rodolf | Equilíbrio de carga para desbloquear o caminho crítico. |
| #12 | Dalton | Concluída por Rodolf e fechada manualmente | Esquecimento do `Closes` no PR. |
| #19 | Dalton | Entregue no último dia | Foi o gargalo da sprint, mas foi concluído a tempo. |

## Revisão (1/12)

- **Sprint Goal:** **Cumprido a 100%**. Entregámos a autenticação, o layout acessível, a estrutura académica e toda a documentação planeada (requisitos, casos de uso e modelo de dados).
- **O que foi demonstrado:** Login a funcionar com sessão, página 403 personalizada e acessível, gestão de turmas (admin) e o modelo de dados completo.
- **Demonstração enviada ao coordenador de turno (data e canal):** A demonstração não foi enviada a tempo. O Product Owner (Rodolf) representou o coordenador, validando que todos os requisitos do produto mínimo para esta fase estavam cumpridos.
- **Itens que não cumpriram a DoD (voltam ao Product Backlog):** Apenas a issue #16 (documentação) transitou para a Sprint 3 por falta de tempo.

## Retrospectiva (1/12)

- **O que correu bem:** A regra dos 2 comentários de linha nos PRs foi cumprida; o CI apanhou erros críticos (ex: MOCK_USERS no login e falta de CSS na 403); a documentação (Casos de Uso, Modelo de Dados) foi concluída antes do código terminar; excelente espírito de equipa na reatribuição de tarefas (Rodolf fez o #7 e o #12, Dalton fez o #19).
- **O que melhorar:** O #19 (caminho crítico) ficou para o último dia e bloqueou o #21, gerando um efeito dominó; os merges voltaram a acontecer perto da meia-noite (22h00); o esquecimento de `Closes #` (caso do #12 e do #21 no primeiro commit).
- **Acções para a Sprint 3:** 
  1. Atacar o CSRF (#24) e os Alunos (#22) no Dia 1 e 2.
  2. Ponto de situação obrigatório às 12h de cada dia para issues bloqueadas.
  3. Evitar merge de código depois das 22:00.
  4. Verificar sempre as palavras-chave (`Closes`) antes de fundir.
- **«Desafio a vigiar» actualizado no `processo.md`:** Sim. O foco será "evitar dependências de última hora em caminhos críticos".

## Métricas de fluxo

| Medida | Valor |
|---|---|
| Trabalho em curso (WIP), máximo atingido | 3 itens (limite máximo da equipa) |
| Débito (throughput): itens concluídos | **8 itens** (100% do Sprint Goal: #11, #23, #19, #21, #7, #14, #13, #12) |
| Idade do item mais antigo em curso | 4 dias (Issue #19, desde 28/11 até 01/12) |
| Tempo de ciclo (abertura do PR até merge) | #64 (Login): ~1h 40m; #72 (Estrutura): ~30h; #79 (Permissões): ~11h |

**Interpretação:** Foi uma sprint de alta intensidade e entrega. O tempo de ciclo curto do Login (#64) mostra que a revisão foi rápida. O tempo de 30h do #72 (Estrutura) reflete o bloqueio de dependência do #19. O débito de 8 itens (mais do que os 9 da sprint anterior, mas com maior complexidade) mostra que a equipa está a estabilizar a velocidade.

## Contribuições e revisões

| Membro | Contribuição relevante (código, testes ou documentação) | PR revisto |
|---|---|---|
| Rodolf | PRs #66, #67, #68, #69, #70, #71, #73, #74, #75, #76, #78. Código do #11 (correção), #23, #21, #14, #7 e #13. | Revisão do PR #64 (Dalton) e PR #79 (Dalton). |
| Dalton | PRs #64, #79. Código do #11 (inicial) e #19. Revisões de código. | Revisão do PR #66, #72 e #73. |