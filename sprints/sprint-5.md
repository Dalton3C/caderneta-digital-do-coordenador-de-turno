# Sprint 5 (10–13 Dez 2026; semanas simuladas 9–10)

## Sprint Goal
Preparar a entrega final e a defesa do projeto. Publicar a aplicação online (com base de dados na cloud), concluir a reflexão individual e o guião de defesa, e implementar extras de valor (relatórios e reuniões) se o tempo permitir.

## Planeamento (feito a 10/12/2026)
**Participantes:** Rodolf (PO) e Dalton (SM). 
**Duração:** 45 min.
**Capacidade:** 4 dias (10 a 13/12). Como o prazo termina a 13/12, a capacidade efetiva é de cerca de 16 a 20 h.
**WIP:** «In progress» ≤ 2 (foco total em finalizar).
**Regras novas:** Nenhum PR de código depois das 18:00 de 12/12. Foco máximo na qualidade da defesa.

| Ordem | Issue | Título | Resp. | Estim. (h) |
|:-:|:-:|---|---|:-:|
| 1 | #45 | docs: Reflexão final (Act. 14) e relatório | Dalton | 3 |
| 2 | #41 | chore: Publicação online (Supabase + Vercel) | Rodolf | 4 |
| 3 | #46 | docs: Guião da defesa e revisão final | Rodolf | 3 |
| 4 | #37 | feat: Relatórios (Ocorrências por turma) | Dalton | 3 |
| 5 | #38 | feat: Reuniões e lembretes (Extra) | Rodolf | 3 |

**Total comprometido:** 16 h (Rodolf 10 h; Dalton 6 h).

### Calendário Previsto
*   **D1 (10/12):** Rodolf faz o setup do Supabase e prepara a Vercel. Dalton começa a Reflexão Final (#45).
*   **D2 (11/12):** Rodolf finaliza a publicação. Dalton faz o Relatório de Ocorrências (#37).
*   **D3 (12/12):** Rodolf prepara o Guião da Defesa (#46) e ensaia a demo. Revisão final do código.
*   **D4 (13/12):** Entrega final e Defesa. Fecho da Sprint.

## Daily

### Dia 1 (10/12)
- **Rodolf:** Fiz — Abertura da Sprint 5 e planeamento. Correção de UI (CSS dos botões, dashboard e navbar). Vou fazer — Concluir o painel de administração e as rotas de edição/apagar. Impedimentos — Nenhum. WIP: 1 em curso.
- **Dalton:** Fiz — []. Vou fazer — []. Impedimentos — Nenhum. WIP: 0.

### Dia 2 (11/12)
- **Rodolf:** Fiz — Sessão altamente produtiva: Criação do Painel Admin (#20), alinhamento dos Requisitos e Casos de Uso ao modelo do Lab03, implementação de lógica de apagar turma (com proteção de FK), editar/apagar ocorrências, alterar estado de alunos e gerir medidas. Correções de CSS, navegação dinâmica e links cruzados. Criação do ficheiro de testes `test_novos_cruds.py` (47 passed) e elaboração da Reflexão (#45) e Guião da Defesa (#46). **Publicação online concluída com sucesso (Supabase PostgreSQL + Vercel)**, resolvendo problemas de dependências (psycopg) e configuração do ambiente cloud. Vou fazer — Preparar os últimos detalhes para a entrega final. Impedimentos — Nenhum. WIP: 0.
- **Dalton:** Fiz — Revisão contínua, aprovação e merge dos PRs #102 (Painel Admin e CRUDs) e #103 (Reflexão e Deploy). Vou fazer — Preparar a apresentação final. Impedimentos — Impossibilidade de desenvolvimento local, foco total em revisão. WIP: 0.

### Dia 3 (12/12)
- **Rodolf:** Fiz — Elaboração do documento `relatorio.md` completo (com todas as 10 partes exigidas, matriz de testes e métricas). Atualização da Reflexão Final (Act. 8) com a verificação da IA, e atualização do README com o link da Vercel. Execução dos scripts de validação (teste em clone limpo e recolha de dados do Git). Vou fazer — Preparar os últimos detalhes para a defesa e encerrar a Sprint amanhã. Impedimentos — Nenhum. WIP: 0.
- **Dalton:** Fiz — Revisão e aprovação final dos PRs (relatório, reflexão e sincronização). Vou fazer — Preparar a apresentação/defesa final. Impedimentos — Nenhum. WIP: 0.

### Dia 4 (13/12)
- **Rodolf:** Fiz — Formatação final do relatório (norma ABNT), exportação para PDF e envio do email ao docente. Vou fazer — Defesa do projeto. Impedimentos — Nenhum. WIP: 0.
- **Dalton:** Fiz — Preparação da apresentação e ensaio. Vou fazer — Defesa do projeto. Impedimentos — Nenhum. WIP: 0.

> **Nota de Fecho:** A issue #42 (Relatório de testes) e #44 (Segurança) foram validadas através dos testes automatizados (47 passed) e da implementação do middleware CSRF, respetivamente, sendo encerradas no último dia.

## Revisão (13/12)
- **Sprint Goal:** **Cumprido a 100%**. A aplicação foi publicada online (Vercel + Supabase), o painel de administração e CRUDs extra foram concluídos, e a documentação de entrega (Relatório, Reflexão e Guião de Defesa) está pronta.
- **O que foi demonstrado:** O sistema online a funcionar, a base de dados na cloud e o fluxo de gestão de ocorrências.
- **Demonstração enviada ao coordenador de turno:** Não aplicável (foco na entrega final ao docente e defesa).
- **Itens que não cumpriram a DoD (voltam ao Product Backlog):** #27, #30, #36, #37, #38 (Extras/Relatórios).

## Retrospectiva (13/12)
- **O que correu bem:** A resiliência extrema da equipa perante as falhas de hardware e energia. A capacidade de integrar o Supabase e a Vercel numa fase final. A qualidade do código garantida pelo CI.
- **O que melhorar:** Gestão de tempo na reta final (deixar a formatação do relatório e o deploy para os últimos dias). Evitar PRs com documentação misturada com correções de UI.
- **Acções para o futuro:** Automatizar o deploy desde a Sprint 1; alocar mais tempo para a redação do relatório final.
- **«Desafio a vigiar» actualizado:** Sim.

## Métricas de fluxo
| Medida | Valor |
|---|---|
| WIP máximo | 2 itens |
| Débito (throughput) | 5 itens principais (Deploy, Admin, Relatório, Guião, Sync) |
| Idade do item mais antigo ainda em curso | 0 (tudo concluído) |
| Tempo de ciclo de 3 issues concluídas | #41: 2 dias; #45: 2 dias; #46: 1 dia |

**Interpretação:** A Sprint 5 teve um foco claro em fechar o produto e preparar a defesa. O fluxo foi estável e o WIP baixo, garantindo que não houvesse sobrecarga na equipa no final.

## Contribuições e revisões
| Membro | Contribuição relevante (código, testes ou documentação) | PR revisto |
|---|---|---|
| Rodolf | #41 (Deploy), #45 (Reflexão/Relatório), #46 (Guião Defesa), #20 (Admin) | #104 |
| Dalton | Revisões e aprovações de todos os PRs da Sprint 5 | #101, #102, #103, #105 |