# Sprint 1 (24–27 Nov 2026; semanas simuladas 1–2)

> **Nota sobre o atraso.** Só começámos a configuração do repositório e do quadro (GitHub Projects)
> às 23h de 24/11 e, por falta de familiaridade com o GitHub Projects e com as restrições
> de protecção da branch `main` (Pull Request e revisão obrigatórios), demorámos mais do que
> o previsto e só terminámos a 25/11. No Dia 1 ficaram feitas a configuração do Git, as leituras
> e o modelo inicial dos ficheiros do repositório, mas não houve trabalho de produto entregue
> nem o quadro ficou operacional. O planeamento foi feito a 25/11 (Dia 2), não a 24/11.
>
> **Nota sobre o quadro.** O GitHub Projects só permite iterações a partir da data actual,
> por isso a iteração «Sprint 1» aparece no quadro a 25–27 Nov. O calendário do enunciado
> mantém-se (Sprint 1: 24–27 Nov) e a etiqueta `sprint-1` será criada a 27/11.

> **Nota sobre a entrega do #9.** O esqueleto da aplicação (#9), previsto para 26/11, foi entregue a 27/11
> por avaria do computador do Dalton. Isso atrasou o #10 e o #11, que dependem dele.

> **Correcções feitas a 29/11/2026.** Ao comparar este ficheiro com o histórico do GitHub, corrigimos:
> as dailies dos dias 2 e 3 (algumas entregas estavam no dia errado), as métricas de fluxo, a
> tabela de contribuições e a tabela de alterações ao plano. O texto original ficou no histórico do Git.

## Sprint Goal

Ter o repositório, o quadro e o acordo de processo (`processo.md`) operacionais, os requisitos
iniciais e o modelo de dados definidos, e uma aplicação FastAPI a correr localmente com login
funcional ligado à base de dados escolhida.

## Planeamento (feito a 25/11/2026)

**Participantes:** Rodolf (Product Owner) e Dalton (Scrum Master). Ambos Developers.
**Duração:** 45 min.
**Capacidade:** 2 pessoas × 3 dias × 6 h = 36 h. Compromisso: ≈ 29 h (80 %), com folga para imprevistos.
**Limites de WIP:** «In progress» ≤ 3 no total (máx. 2 por pessoa); «In review» ≤ 2.
**Estado inicial no quadro:** todas as issues desta sprint em «Ready».

### Issues escolhidas (por ordem de prioridade)

| Ordem | Issue | Título | Responsável | Estim. (h) |
|:-:|:-:|---|---|:-:|
| 1 | #8 | docs: Decisões técnicas (ADR-001 a 003) e registo de IA | Rodolf | 2 |
| 2 | #9 | chore: Esqueleto FastAPI + Jinja2 + Tailwind + CI | Dalton | 4 |
| 3 | #10 | feat: Ligação à BD, modelo Utilizador e migração | Rodolf | 4 |
| 4 | #11 | feat: Login e logout com bcrypt e sessão | Dalton | 4 |
| 5 | #5 | docs: Actores, perfis, requisitos funcionais e não funcionais | Rodolf | 4 |
| 6 | #6 | docs: Histórias de utilizador dos módulos 1 e 2 | Rodolf | 2 |
| 7 | #7 | docs: Modelo de dados v1 | Dalton | 3 |
| 8 | #1 | docs: processo.md — Valores do grupo (Act. 1) | Rodolf | 1,5 |
| 9 | #2 | docs: processo.md — Equipa (Act. 2) | Dalton | 1,5 |
| 10 | #3 | docs: processo.md — Eventos adaptados (Act. 3) | Dalton | 2 |
| 11 | #4 | docs: processo.md — Objectivo do Produto, Sprint 1 e DoD (Act. 4) | Rodolf | 2 |

**Total estimado:** 30 h (Rodolf 15,5 h; Dalton 14,5 h).

### Itens que passam para a Sprint 2 por causa do atraso

- #12 docs: processo.md — Regras do quadro e WIP (Act. 5)
- #13 docs: Histórias dos módulos 3 a 5 e ordem do backlog justificada
- #14 docs: Diagrama de casos de uso

**Se a capacidade não chegar, caem primeiro** as histórias dos módulos 1 e 2 e, a seguir,
o registo das decisões técnicas, que passam para a Sprint 2.

## Daily  (corrigida)

### Dia 1 (24/11) — registado a 25/11
- **Rodolf:** Fiz — leituras dos guias (Manifesto Ágil, Scrum Guide, Kanban Guide e GitHub Docs) com notas guardadas; criação do modelo inicial dos ficheiros do repositório (`README.md`, `processo.md`, `docs/ia.md` e `sprints/sprint-1..5.md`), sem os finalizar; início da configuração do quadro às 23h. Vou fazer — tornar o quadro público e dar acesso ao `judsonp`; configurar as 5 iterações, as vistas e as automações; criar as labels e as issues da Sprint 1 com responsável e estimativa; planear a sprint. Impedimentos — pouca familiaridade com o GitHub Projects e com a protecção da `main`; a configuração do quadro começou às 23h e não ficou concluída, e as tarefas planeadas passaram para o Dia 2.
- **Dalton:** Fiz — configuração do Git; leituras dos guias. Vou fazer — (o plano dele para o Dia 1). Impedimentos — pouca familiaridade com a protecção da `main`.

### Dia 2 (25/11)
- **Rodolf:** Fiz – configuração do quadro; criação das labels e issues; planeamento (PR #48); #1 Valores (PR #49), #8 Decisões técnicas (PR #50), #4 Objectivo do Produto e DoD (PR #51), #5 Actores/perfis/RF/RNF (PR #52) e #6 Histórias dos módulos 1 e 2 (PR #55); issues US01 (#53) e US02 (#54); evidências do dia (PR #56). Vou fazer – o #10 quando o #9 estiver fundido. Impedimentos – o #9 ainda não existe.
- **Dalton:** Fiz – revisão e aprovação dos PRs #47 a #52, #55 e #56. Vou fazer – o #9 (esqueleto FastAPI).

### Dia 3 (26/11) — registado a 27/11
- **Rodolf:** Sem entregas no GitHub. Aguardei a conclusão do #9 para arrancar com o #10. Impedimentos – o #9 não estava pronto.
- **Dalton:** Fiz – tentativa de concluir o esqueleto FastAPI. Impedimentos – avaria no computador pessoal.

### Dia 4 (27/11)
- **Rodolf:** Fiz – correção do CI do PR #57 (pythonpath e README), documentação técnica no README (PR #58), #10 base de dados (PR #59), redação das secções Equipa e Eventos (dentro do PR #59) e o PR de fecho (#60).
- **Dalton:** Fiz – #9 (PR #57), revisão e aprovação dos PRs #58 a #61. Impedimentos – computador recuperado.

## Alterações ao plano durante a sprint
| Issue | Plano original | O que aconteceu | Motivo |
|---|---|---|---|
| #9 | Dalton, 26/11 | Entregue a 27/11 (PR #57) | Avaria do computador do Dalton |
| #10 | Rodolf, depois do #9 | Entregue a 27/11 às 23:17 (PR #59) | Dependia do #9 |
| #11 | Dalton | **Não iniciada**; passa para a Sprint 2 | Dependia do #9 e do #10 |
| #2, #3 | Dalton | Entregues a 27/11 **dentro do PR #59** e fechadas pelo PR #60 | Falta de tempo; PR misturado |
| #7 | Dalton | Passa para a Sprint 2 | Sem capacidade |

## Revisão (27/11)

- **O que foi demonstrado:** A aplicação FastAPI a arrancar localmente (rota `/health` a devolver `{"status":"ok"}`), a ligação à base de dados SQLite funcional, o modelo de dados (com a tabela de utilizadores e os 3 perfis), o quadro Kanban operacional (com iterações e labels) e o fluxo de CI a bloquear erros.
- **Demonstração enviada ao coordenador de turno (data e canal):** 27/11/2026, via WhatsApp (vídeo de 1 minuto a mostrar a app a arrancar e o quadro).
- **Retorno recebido:** Sem retorno do coordenador até ao fecho da sprint. O Product Owner (Rodolf) representou o coordenador, validando que o esqueleto e a base de dados eram o alicerce correto para os próximos módulos, e ajustou o backlog.
- **Itens que não cumpriram a Definição de Pronto (voltam ao Product Backlog):** 
  - #7 (Modelo de dados v1): Movido para a Sprint 2 por falta de capacidade (a equipa focou-se em desbloquear o código).
  - #11 (Login): A dependência do #9 (esqueleto) atrasou o arranque, pelo que o login passa para a Sprint 2.
- **Sprint Goal:** cumprido **em parte**: processo, repositório, quadro, requisitos e BD operacionais; o login não ficou pronto.

## Retrospectiva (27/11)

- **O que correu bem:** O quadro público e organizado; o planeamento e as dailies registados via PR; o CI apanhou um erro crítico (README apagado e falha no pytest) antes de chegar à `main`; a capacidade de replaneamento do Scrum perante a avaria de hardware.
- **O que melhorar:** Dependência de um só computador; um PR foi aprovado com o CI vermelho; edição directa da branch do autor (o que criou o bug do README); dailies registadas com um dia de atraso; PR misturado (#59) e PR só para fechar issues (#60); aprovações sem comentários e merges em segundos; fecho da sprint às 23:46.
- **Acção para a Sprint 2:** Correr `pytest` e `ruff` num clone limpo antes de abrir cada PR; usar a opção "Request changes" no GitHub em vez de editar a branch do colega; só aprovar PRs com o CI verde; o Dalton passa a usar o editor web do GitHub quando o PC falhar; registar a daily no próprio dia; um PR por issue com `Closes #n`; mínimo de dois comentários de revisão por PR de código; último PR de código às 15h.
- **«Desafio a vigiar» actualizado no `processo.md`:** Sim.

## Métricas de fluxo (corrigidas)
| Medida | Valor |
|---|---|
| Trabalho em curso (WIP), máximo atingido | Não medido durante a sprint (acção de melhoria: registar na daily) |
| Débito (throughput) | 9 itens (25/11: 5; 26/11: 0; 27/11: 4); 23 h de 30 h planeadas |
| Idade do item mais antigo ainda em curso | Nenhum em curso no fim; #7, #11 e #53 não foram iniciados |
| Tempo de ciclo (abertura do PR até merge) | #49: 2 min; #57: 1 h 19 min; #59: 2 min |

**Interpretação:** O fluxo foi irregular: cinco issues a 25/11, nenhuma a 26/11 e quatro a 27/11, o que mostra um ponto único de falha (o #9 num só computador) que bloqueou #10 e #11. Quase tudo foi fechado nas últimas horas. O tempo de ciclo do #57 (1h19) mostra que foi o único PR que exigiu verdadeira revisão e correção, enquanto os outros foram fundidos quase instantaneamente (o que contraria a nossa regra de revisão, a melhorar na Sprint 2).

## Contribuições e revisões
| Membro | Contribuição relevante (código, testes ou documentação) | PR revisto |
|---|---|---|
| Rodolf | Documentação (PRs #48, #49, #50, #51, #52, #55), correção do CI (#57), README (#58), BD e processo (#59, #60). | #57 |
| Dalton | Esqueleto FastAPI (#57). Revisões e aprovações dos PRs #47 a #52, #55, #56 e #58 a #61. | #47-#52, #55, #56, #58-#61 |