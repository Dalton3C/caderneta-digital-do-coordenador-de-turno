# Reflexão Final (Actividade 14)

**Grupo:** Dalton e Rodolf
**Disciplina:** Engenharia de Software I

## 1. A nossa evolução: da Sprint 1 à Sprint 5
A nossa maior conquista neste projeto foi a evolução na forma como encaramos o desenvolvimento de software. Na Sprint 1, estávamos focados em configurar ferramentas e o processo era rígido; perdemos tempo com imprevistos (como a avaria do computador) porque não tínhamos margem de manobra. Na Sprint 5, a equipa é capaz de antecipar riscos, dividir caminhos críticos (como fizemos na Sprint 3 e 4) e usar o processo ágil para nos adaptarmos, em vez de apenas seguirmos um plano.

## 2. O que funcionou bem (Práticas Ágeis)
*   **Scrum e Kanban:** O quadro Kanban no GitHub Projects foi vital. O limite de WIP (Work in Progress) forçou-nos a terminar tarefas antes de começar novas. O Scrum deu-nos o ritmo com as Sprints e as Dailies escritas, que nos mantiveram alinhados mesmo em dias de falha de comunicação.
*   **Integração Contínua (CI):** O GitHub Actions com `ruff` e `pytest` foi o nosso "salva-vidas". Apanhou erros de sintaxe, falhas de lógica e protegemos a `main` de código quebrado, garantindo sempre uma versão funcional para a defesa.
*   **Documentação viva:** Os ADRs (Decisões de Arquitetura) e os Requisitos foram escritos não apenas para a nota, mas para nos guiar. As auditorias de UX/UI (Nielsen e WCAG) obrigaram-nos a olhar para o produto com os olhos do utilizador.

## 3. O uso da Inteligência Artificial
A IA foi uma excelente parceira de equipa, mas exigiu rigor. Usámo-la para:
*   Acelerar a criação de templates repetitivos (CRUDs) e explicar conceitos (como o middleware ASGI para o CSRF).
*   Revisão de código e testes.
*   *Limitação:* Percebemos rapidamente que a IA não "conhece" o contexto do nosso projeto e, por vezes, sugere código que quebra os nossos testes. A regra de ouro foi sempre a mesma: **"Ler a documentação oficial e testar localmente"**.

## 4. Desafios Superados
O maior desafio não foi técnico, foi humano. A gestão de imprevistos (falta de energia elétrica, problemas de hardware e dias nulos) testou a nossa resiliência. Aprendemos que a comunicação constante e a assunção de responsabilidades (o PO fazer código crítico, o SM facilitar as revisões remotamente) são o que separa uma equipa que falha de uma equipa que entrega.

## 5. Conclusão
O projeto Caderneta Digital entregou uma solução funcional, segura e acessível. Mais do que um sistema, entregamos um produto pensado para resolver a dor real de um coordenador de turno. Saimos desta unidade curricular com uma base sólida não apenas de código Python, mas de engenharia de software aplicada.

## 6. Verificação da Inteligência Artificial (Actividade 8)

Para cumprir o requisito de validar o uso da IA, fizemos o seguinte teste:
*   **Pergunta à IA:** *"Qual é o propósito e a duração do evento Sprint Planning no Scrum?"*
*   **Resposta da IA (resumo):** *"O Sprint Planning serve para definir o que será feito na sprint. A duração máxima é de 8 horas para um sprint de 1 mês."*
*   **Verificação na fonte oficial (The Scrum Guide 2020, p. 8):** A resposta da IA estava incompleta. O Guia especifica que o Sprint Planning não serve apenas para "definir o que fazer", mas aborda três tópicos obrigatórios: *Why* (porque é que a sprint é valiosa), *What* (o que pode ser feito) e *How* (como será feito o trabalho).
*   **Aplicação no nosso projeto:** Adaptámos as nossas reuniões de planeamento para responder a estes três tópicos, garantindo que a nossa equipa (mesmo sendo só dois elementos) não ignorava o "Porquê" (o Sprint Goal) e o "Como" (as tarefas técnicas).