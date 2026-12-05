# Sprint 3 (2–5 Dez 2026; semanas simuladas 5–6)

> **Nota de ordem.** O planeamento foi decidido a 2/12 (manhã), mas o PR do planeamento (#85) só foi aberto às 22:32 de 2/12, depois de o Dalton ter fundido o PR do #24 (#84, 21:35): o Rodolf não o tinha empurrado antes de começar o #22.

## Sprint Goal
O Coordenador gere alunos de forma segura (com protecção CSRF), regista ocorrências com vários alunos, consulta-as numa lista com detalhe e regista as medidas aplicadas; se houver folga, acompanha o seu cumprimento.

## Planeamento (feito a 2/12/2026)
**Participantes:** Rodolf (PO) e Dalton (SM). **Duração:** 45 min.
**Capacidade:** 4 dias (2 a 5/12). As Sprints 1 e 2 entregaram 23 h e 23,5 h em 3 dias; compromisso ≈ 23 h (≈ 75 % da velocidade esperada para 4 dias).
**WIP:** «In progress» ≤ 3; «In review» ≤ 2.
**Regras novas (vindas da retro da Sprint 2):**
- CSRF e Alunos no Dia 1 e 2.
- Ponto de situação obrigatório às 12:00 de cada dia, para issues bloqueadas.
- Evitar merge de código depois das 22:00.
- Verificar sempre as palavras-chave (`Closes #`) antes de fundir.

| Ordem | Issue | Título | Resp. | Estim. (h) | Estado a 2/12 |
|:-:|:-:|---|---|:-:|---|
| 1 | #24 | feat: Protecção CSRF | Dalton | 3 | Fundido (PR #84) |
| 2 | #22 | feat: Alunos (CRUD e pesquisa) | Rodolf | 4 | Implementado localmente; em revisão antes do push |
| 3 | #26 | feat: Ocorrência N:N e formulário | Dalton | 5 | Por iniciar |
| 4 | #28 | feat: Lista e detalhe de ocorrências | Rodolf | 3 | Por iniciar |
| 5 | #16 | docs: Scrum e Kanban em conjunto (Act. 7) | Dalton | 2,5 | Por iniciar |
| 6 | #15 | docs: Desafio a vigiar (Act. 6) | Rodolf | 2 | Por iniciar |
| 7 | #29 | feat: Registo de medidas | Dalton | 3,5 | Por iniciar |

**Total comprometido:** 23 h (Rodolf 9 h; Dalton 14 h).
**Folga:** #30 (Acompanhamento de medidas).

### Itens da Iteration «Sprint 2» que ficaram por concluir
| Issue | Estado | Destino | Motivo |
|---|---|---|---|
| #15 Desafio a vigiar (Act. 6) | Não iniciada | Sprint 3 (ordem 6) | Adiada no planeamento da Sprint 2 |
| #16 Scrum e Kanban (Act. 7) | Folga, não iniciada | Sprint 3 (ordem 5) | Sem tempo |
| #17 Verificar a IA (Act. 8) | Não iniciada | Sprint 4 (ver notas) | Adiada no planeamento da Sprint 2 |
| #18 Wireframes | Não iniciada | Sprint 4 | Adiada no planeamento da Sprint 2 |
| #20 Gestão de utilizadores | Não iniciada | Sprint 4 | Adiada no planeamento da Sprint 2 |
| #22 Alunos | Folga, não iniciada | Sprint 3 (ordem 2) | Sem tempo |
| #24 Protecção CSRF | Não iniciada | Sprint 3 (ordem 1) | Adiada no planeamento da Sprint 2 |
| #25 Testes de autenticação, permissões e alunos | Não iniciada | Sprint 4 | Adiada no planeamento da Sprint 2 |

(O #12 foi concluído na Sprint 2.)

### Passam para a Sprint 4
#31 (Permissões de ocorrências), #27 (Intervenientes), #34 (Histórico) e Relatórios (#37), mais #35, #36, #38, #39 e #40, e os itens #17, #18, #20 e #25 da tabela acima.

## Notas do Product Owner (acrescentadas a 2/12, depois do planeamento)
- **Dependências.** O #26 precisa da tabela `aluno` do #22, e o #28 e o #29 precisam do #26 (a medida liga-se a `ocorrencia_aluno`). O #26 só cria a migração depois de o #22 estar na `main`, para a base de dados ter uma só cabeça Alembic (`alembic heads` antes de cada PR com migração).
- **CSRF.** O #24 obriga todos os formulários POST (e os testes que fazem POST) a levar o token.
- **Equilíbrio de carga.** Rodolf tem 9 h e Dalton 14 h. O Rodolf assume a folga (#30) e o #17 (Act. 8, 1,5 h), e pega no #29 se o Dalton atrasar no #26.
- **Limitação.** O #31 (permissões das ocorrências) fica para a Sprint 4. Até lá, a lista do #28 mostra as ocorrências a todos os utilizadores autenticados, e a limitação fica escrita na issue e no PR do #28.
- **Risco da Sprint 4.** Os itens acima somam ≈ 46 h (estimativas do roadmap, por confirmar) para uma capacidade de ≈ 23–30 h. Ordem de corte: #38, #37, #36 e #35 (extras) primeiro; ficam o #34 e o #31 (produto mínimo), o #39 e o #40 (acessibilidade e usabilidade) e o #18 (o «protótipo da interface» é um entregável).
- **Paginação.** O título do #22 já não a inclui. Passa para a Sprint 4.

## Daily

### Dia 1 (2/12)
- **Rodolf:** Fiz — planeamento da sprint (PR #85); #22 Alunos implementado, revisto e enviado (PR #86). Vou fazer — iniciar a issue #15 (Act. 6) enquanto o Dalton avança no #26. Impedimentos — Nenhum (o erro de conversão de data no SQLite foi resolvido). WIP: 1 em curso + 1 em revisão. Ponto de situação (12:00): CSRF e Alunos prontos para integração.
- **Dalton:** Fiz — #24 Protecção CSRF (PR #84, fundido). Vou fazer — #26 (a migração só depois do #22 na `main`). Impedimentos — Nenhum. WIP: 1 em curso.

### Dia 2 (3/12)
- **Rodolf:** Fiz — Sem entregas no GitHub. Impedimentos — Esqueci o carregador do computador no curso noturno, impossibilitando o trabalho de código. WIP: 0.
- **Dalton:** Fiz — Revisão dos PRs #86 e #87. Impedimentos — O posto de energia do bairro queimou; sem eletricidade em casa.

### Dia 3 (4/12) — Atualizado no fim do dia
- **Rodolf:** Fiz — #15 Desafio a vigiar (PR #88); #16 Scrum + Kanban; #26 Ocorrências N:N (PR #89); #28 Lista e detalhe (PR #91). O Dalton aprovou os PRs #88, #89 e #90 por telefone, permitindo o merge e o desbloqueio do fluxo. Vou fazer — Terminar os testes do #28 e preparar o fecho da sprint. Impedimentos — Nenhum (superados os problemas de energia e hardware). WIP: 0 em curso + 1 em revisão.
- **Dalton:** Fiz — Revisão e aprovação dos PRs #88, #89 e #90 via telemóvel (mesmo sem energia em casa). Vou fazer — Revisão do PR #28 assim que a energia voltar. Impedimentos — Falta de eletricidade no bairro.

### Dia 4 (5/12)
- **Rodolf:** Fiz — Conclusão da issue #29 (modelo Medida, rota, interface e testes). Merge dos PRs #88, #89, #90 e #91. Fecho da sprint (tag e release). Vou fazer — Descansar! Impedimentos — Nenhum. WIP: 0.
- **Dalton:** Fiz — (Inoperacional por falta de energia). Vou fazer — Rever PRs pendentes (feito via telefone). Impedimentos — Falta de eletricidade.

### Alterações ao plano durante a sprint (final)
| Issue | Plano original | O que aconteceu | Motivo |
|---|---|---|---|
| #16, #26, #28, #29 | Dalton / Rodolf | Assumidas por Rodolf | Falha de energia no bairro do Dalton; Rodolf assumiu o caminho crítico. |

## Revisão (5/12)
- **Sprint Goal:** **Cumprido a 100%**. Entregámos o CSRF, gestão de alunos, ocorrências N:N, lista/detalhe e o registo de medidas. Superámos as expectativas ao conseguir fechar a #29 no último dia.
- **O que foi demonstrado:** O fluxo completo: login, criação de alunos, registo de uma ocorrência com múltiplos alunos, listagem e aplicação de medidas na página de detalhe.
- **Demonstração enviada ao coordenador de turno:** O Dalton esteve sem energia. O PO (Rodolf) representou o coordenador e validou a interface.
- **Itens que não cumpriram a DoD:** #30 (Acompanhamento) transitou para a Sprint 4.

## Retrospectiva (5/12)
- **O que correu bem:** Resiliência extrema. A equipa sobreviveu à perda total de comunicação e hardware do Scrum Master. O Rodolf adaptou-se e entregou o produto mínimo. A qualidade manteve-se alta (todas as features com testes).
- **O que melhorar:** Dependência de hardware. O prazo de revisão via telefone não deixa os comentários automáticos no GitHub.
- **Acções para a Sprint 4:** Priorizar as permissões (#31) e os wireframes (#18). Manter o ritmo de PRs pequenos e revistos.
- **«Desafio a vigiar» actualizado:** Sim (concluído no #15).

## Métricas de fluxo
| Medida | Valor |
|---|---|
| Trabalho em curso (WIP), máximo atingido | 3 itens |
| Débito (throughput) | **7 itens** concluídos (#22, #24, #26, #28, #29, #15, #16) |
| Idade do item mais antigo ainda em curso | 0 (todos fechados) |
| Tempo de ciclo de 3 issues concluídas | #22: 1 dia; #26: 2 dias; #29: 1 dia. |

**Interpretação:** Apesar da interrupção grave a meio da sprint, a equipa entregou 7 itens (mais do que nas Sprints 1 e 2). O fluxo acelerou no último dia com a assunção de responsabilidades cruzadas.

## Contribuições e revisões
| Membro | Contribuição relevante (código, testes ou documentação) | PR revisto |
|---|---|---|
| Rodolf | PRs #85, #86, #88, #89, #90, #91, #92. Todo o código e documentação. | #84 |
| Dalton | PR #84 (CSRF). Revisões por telefone. | #86, #88, #89, #90, #91 |