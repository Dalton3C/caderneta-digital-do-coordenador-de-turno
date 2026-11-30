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
- **Rodolf:** Fiz – Testes do login e `conftest.py` partilhado, correção do `auth.py` (PR fundido). Conclusão do Diagrama de Casos de Uso (#14, PR #73). Arranque da Estrutura Académica (#21, Draft PR #72). **Apoio à equipa: concluí o Modelo de Dados v1 (#7, PR #74)**. Revisão do PR do Dalton. Vou fazer – Aguardar o #19 para fechar o #21; avançar para as Histórias dos módulos 3 a 5 (#13). Impedimentos – O #21 está bloqueado à espera do #19. WIP: 3.
- **Dalton:** Fiz – Arranque do #19 (Controlo de acesso). Revisão do PR #73 (Casos de uso) com 2 comentários de linha. Vou fazer – Terminar o #19. Impedimentos – Nenhum. WIP: 2.

> **Nota de Transparência:** A issue #11 (Login) foi movida para *Done* no quadro a 29/11 por ação do workflow automático. No entanto, não tinha testes e a implementação ainda estava a usar dados falsos (`MOCK_USERS`). A Definição de Pronto (DoD) só ficou verdadeiramente cumprida a 30/11, após o merge do PR de testes, que adicionou a cobertura e a ligação à base de dados.

### Alterações ao plano durante a sprint (atualizado)
| Issue | Plano original | O que aconteceu | Motivo |
|---|---|---|---|
| #11 | Dalton | Concluída por Rodolf (PR de testes e correção) | O código inicial não tinha testes nem ligação à BD real. |
| #21 | Rodolf | Em Draft (bloqueada) | Depende do #19 (`require_role`) do Dalton para os testes passarem. |
| #14 | Rodolf | Concluída antes do previsto | Boa gestão de tempo enquanto o código bloqueado não avançava. |
| #7 | Dalton | **Concluída por Rodolf (PR #74)** | **Equilíbrio de carga e desbloqueio do caminho crítico (#19) pelo Dalton.** |