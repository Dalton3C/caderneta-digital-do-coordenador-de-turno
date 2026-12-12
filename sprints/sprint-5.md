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
- **Rodolf:** Fiz — Elaboração do documento `relatorio.md` completo (com todas as 10 partes exigidas, matriz de testes e métricas). Atualização da Reflexão Final (Act. 8) com a verificação da IA, e atualização do README com o número do grupo. Execução dos scripts de validação (teste em clone limpo e recolha de dados do Git). Vou fazer — Preparar os últimos detalhes para a defesa e encerrar a Sprint amanhã. Impedimentos — Nenhum. WIP: 0.
- **Dalton:** Fiz — Revisão e aprovação final dos PRs (relatório, reflexão e sincronização). Vou fazer — Preparar a apresentação/defesa final. Impedimentos — Nenhum. WIP: 0.

### Dia 4 (13/12)

## Revisão (13/12)
- **Sprint Goal:** 
- **O que foi demonstrado:** 
- **Demonstração enviada:** 
- **Retorno recebido:** 
- **Itens que não cumpriram a DoD:** 

## Retrospectiva (13/12)
- **O que correu bem:** 
- **O que melhorar:** 
- **«Desafio a vigiar» actualizado:** 

## Métricas de fluxo
| Medida | Valor |
|---|---|
| WIP máximo | |
| Débito (throughput) | |
| Idade do item mais antigo ainda em curso | |
| Tempo de ciclo de 3 issues concluídas | |

## Contribuições e revisões
| Membro | Contribuição relevante (código, testes ou documentação) | PR revisto |
|---|---|---|
| Rodolf | | |
| Dalton | | |