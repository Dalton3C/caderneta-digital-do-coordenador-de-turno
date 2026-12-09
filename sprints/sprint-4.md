# Sprint 4 (6–9 Dez 2026; semanas simuladas 7–8)

## Sprint Goal
Finalizar o Produto Mínimo Obrigatório (MVP) com a consulta do histórico do aluno e as permissões de ocorrências por perfil. Concluir os entregáveis de avaliação (auditorias de usabilidade/acessibilidade, protótipo/wireframes, README completo e reflexão final).

## Planeamento (feito a 6/12/2026)
**Participantes:** Rodolf (PO) e Dalton (SM). 
**Duração:** 45 min.
**Capacidade:** 4 dias (6 a 9/12). A capacidade é semelhante às sprints anteriores (≈ 23 h).
**WIP:** «In progress» ≤ 3; «In review» ≤ 2.
**Regras novas:** O foco é a qualidade e os entregáveis obrigatórios. Nenhum PR de código deve ficar para o último dia.

| Ordem | Issue | Título | Resp. | Estim. (h) | Estado |
|:-:|:-:|---|---|:-:|---|
| 1 | #31 | feat: Permissões de ocorrências por perfil | Dalton | 3 | Código concluído; PR a abrir |
| 2 | #34 | feat: Histórico do aluno (MVP obrigatório) | Dalton | 4 | Por iniciar |
| 3 | #18 | docs: Wireframes e Protótipo da interface | Rodolf | 3 | Transita para o Dia 2 (D2) |
| 4 | #39 | docs: Auditoria WCAG 2.2 e correções | Rodolf | 2 | Por iniciar |
| 5 | #40 | docs: Revisão pelas 10 heurísticas de Nielsen | Rodolf | 2 | Por iniciar |
| 6 | #43 | docs: README (Doc. técnica, Manual, Relatório de testes) | Rodolf | 3 | Por iniciar |
| 7 | #45 | docs: Reflexão final (Act. 14) e relatório | Dalton | 3 | Por iniciar |
| 8 | #46 | docs: Guião da defesa e revisão final | Rodolf | 3 | Por iniciar |

**Total comprometido:** 23 h (Rodolf 12 h; Dalton 10 h).
**Passam para a Sprint 5 (últimos dias):** #37 (Relatórios), #36 (Contactos), #38 (Reuniões), #41 (Publicação online) e #44 (Segurança extra). Apenas se houver tempo.

### Calendário Previsto
*   **D1 (6/12):** Dalton abre PR da #31; Rodolf faz a abertura da sprint.
*   **D2 (7/12):** Dalton inicia o #34 (Histórico). Rodolf faz o #18 (Protótipo) e #39 (Auditoria WCAG).
*   **D3 (8/12):** Dalton faz o #45 (Reflexão). Rodolf faz o #43 (README) e #40 (Heurísticas).
*   **D4 (9/12):** Revisão geral, #46 (Guião da defesa), cerimónias de fecho.

## Daily

### Dia 1 (6/12)
- **Rodolf:** Fiz — Abertura da Sprint 4 (PR #93, fundido). Início da revisão do PR da #31. Vou fazer — Pausa por motivos pessoais (o #18 transita para o Dia 2). Impedimentos — Motivos pessoais imprevistos. WIP: 0 em curso + 1 em revisão.
- **Dalton:** Fiz — Conclusão do código da issue #31 (Permissões) e abertura do PR (#94). Vou fazer — Aguardar a revisão do Rodolf. Impedimentos — Nenhum. WIP: 1 em curso + 1 em revisão.

### Dia 2 (7/12)
- **Rodolf:** Fiz — Revisão e aprovação do PR #94 (#31). Vou fazer — Issue #18 (Protótipo/Wireframes) e Issue #39 (Auditoria WCAG 2.2). Impedimentos — Nenhum. WIP: 2 em curso.
- **Dalton:** Fiz — Aguardar merge do PR #94. Vou fazer — Arrancar com a issue #34 (Histórico do Aluno - MVP). Impedimentos — Nenhum. WIP: 1 em curso.

### Dia 3 (8/12)
- **Rodolf:** Fiz — Auditoria de acessibilidade e usabilidade (docs/auditorias.md), wireframes (docs/prototipo.md), correção de UI (erros duplicados e alinhamento), conclusão da US02 (edição de turmas e perfil do aluno) e **assunção da issue #34 (Histórico do Aluno)**. Vou fazer — Iniciar o README (#43) e assumir a issue #34. Impedimentos — Nenhum. WIP: 0 em curso + 1 em revisão.
- **Dalton:** Fiz — Revisão e aprovação do PR #96 (#18, #39, #40). Vou fazer — Revisão do PR #97. Impedimentos — Nenhum. WIP: 0.

### Dia 4 (9/12)
- **Rodolf:** Fiz — Fecho do README (#43), regras de uso de IA, seed com ocorrências/medidas (#32), melhorias de UI (links de navegação e botões de voltar dinâmicos) e preparação do fecho da Sprint. Vou fazer — Tag e Release. Impedimentos — Nenhum. WIP: 0.
- **Dalton:** Fiz — Revisão dos PRs abertos. Vou fazer — Preparar a defesa. Impedimentos — Nenhum. WIP: 0.

## Revisão (9/12)
- **Sprint Goal:** **Cumprido a 100%**. O Produto Mínimo Obrigatório (MVP) está concluído (Alunos, Ocorrências, Medidas, Histórico). Auditorias, protótipo e README entregues.
- **O que foi demonstrado:** Dashboard, criação de ocorrências, lista com filtros, página de detalhe, aplicação de medidas e visualização do histórico do aluno.
- **Demonstração enviada ao coordenador de turno:** Não foi possível enviar. O Product Owner (Rodolf) representou o coordenador de turno, validando a interface e o cumprimento do Produto Mínimo.
- **Retorno recebido:** O PO validou que o sistema cumpre os requisitos de gestão de ocorrências e medidas, superando a abordagem manual anterior.
- **Itens que não cumpriram a DoD (voltam ao Product Backlog):** #27, #30, #36, #37, #38 (Extras) transitam para a Sprint 5.

## Retrospectiva (9/12)
- **O que correu bem:** A capacidade de recuperação após um dia nulo (D2). A equipa reorganizou-se, o Rodolf assumiu o histórico do aluno e fechámos o MVP com um dia de antecedência. A qualidade do código manteve-se alta.
- **O que melhorar:** O dia nulo quebrou o ritmo inicial. A revisão de código ainda demora quando dependemos de aprovação externa.
- **Acções para a Sprint 5:** Focar 100% na publicação online (Vercel/Supabase) e na preparação da defesa. Testar o fluxo completo na cloud.
- **«Desafio a vigiar» actualizado no `processo.md`:** Sim.

## Métricas de fluxo
| Medida | Valor |
|---|---|
| WIP máximo | 2 itens |
| Débito (throughput) | 5 itens de código (#31, #34, #54, #97, UI fixes) + 3 itens de documentação (#18, #39, #40) + README |
| Idade do item mais antigo ainda em curso | 0 (tudo fechado) |
| Tempo de ciclo de 3 issues concluídas | #31: 1 dia; #34: 1 dia; #54: 2 dias |

**Interpretação:** A Sprint 4 foi altamente produtiva. O facto de termos concluído o MVP com 1 dia de antecedência deixa a equipa numa posição confortável para a Sprint 5, permitindo focar na qualidade da publicação e na defesa.

## Contribuições e revisões
| Membro | Contribuição relevante (código, testes ou documentação) | PR revisto |
|---|---|---|
| Rodolf | #18, #39, #40, #43, #54, #97, #34, #32 | #95 |
| Dalton | #31, revisões de código | #18, #34, #54 |