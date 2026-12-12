# Processo da equipa: Caderneta Digital

Acordo de trabalho do grupo. Cada secção corresponde a uma actividade da Parte I do Lab #02.

## Valores do grupo

Estes são os quatro valores do Manifesto Ágil e o que o nosso grupo decide fazer, na Caderneta Digital, quando a esquerda e a direita entram em conflito.

| Valor do Manifesto | Decisão concreta do grupo | O que continua a ter valor (lado direito) |
|---|---|---|
| Indivíduos e interacções mais do que processos e ferramentas | Quando um de nós fica bloqueado ou não tem a certeza do que fazer ou de como o fazer, avisa o colega por WhatsApp ou chamada em vez de esperar pela daily escrita, e o que ficar decidido é registado na issue ou no PR. Cada PR é revisto pelo colega, para que os dois percebam o que foi feito. Só adoptamos uma ferramenta nova se os dois a usarmos e ficar escrita em «Ferramentas». | Os processos e as ferramentas dão-nos estrutura: a Definição de Pronto, os limites de WIP, o GitHub Projects e a revisão obrigatória nos PRs (a `main` está protegida). |
| Software em funcionamento mais do que documentação abrangente | No fim de cada sprint existe um Incremento que cumpre a Definição de Pronto, corre localmente, é demonstrado na revisão e fica marcado com a etiqueta `sprint-N`; um item que não cumpre a Definição de Pronto volta ao Product Backlog. Os documentos são curtos e actualizados quando o software muda. | Os documentos exigidos continuam a ter valor: requisitos, casos de uso, modelo de dados, README e relatório de testes explicam o que o software faz e como executá-lo. |
| Colaboração com o cliente mais do que negociação de contratos | No fim de cada sprint enviamos ao coordenador de turno uma demonstração de 1 a 2 minutos no grupo de WhatsApp e registamos o retorno no `sprint-N.md`; as dúvidas vão com captura de ecrã e contexto. Se não houver retorno, o Product Owner representa o coordenador e fica escrito. | O enunciado e o produto mínimo (os cinco módulos) continuam a definir o âmbito que temos de entregar. |
| Responder a mudanças mais do que seguir um plano | Quando um atraso, um bloqueio ou o retorno do coordenador mostra que o plano deixou de servir, o Product Owner reordena o Product Backlog e a equipa ajusta o que cabe na sprint no próprio dia, e fica registado no `sprint-N.md`. O Sprint Goal mantém-se durante a sprint; o que se renegoceia é o âmbito. Foi o que fizemos na Sprint 1: com um dia de atraso, mantivemos as datas e passámos três itens para a Sprint 2. | O plano continua a orientar-nos: o Sprint Goal, o roadmap das cinco sprints e o prazo de entrega de 13/12. |

**Porque «mais do que» não significa «em vez de».** O Manifesto afirma que há valor nos itens da direita, mas que valoriza mais os da esquerda; não manda eliminá-los. Ler «em vez de» levar-nos-ia a não escrever documentação nenhuma. No nosso projecto, valorizar mais o software em funcionamento do que a documentação abrangente não nos dispensa dos requisitos, dos casos de uso, do modelo de dados e do README, que o enunciado exige e que explicam o que o software faz. Significa que, quando o tempo apertou na Sprint 1, passámos para a Sprint 2 o diagrama de casos de uso e as histórias dos módulos 3 a 5, e mantivemos no plano o esqueleto da aplicação e o login. Assim, a documentação acompanha o software em vez de o preceder.

*Fonte: Beck et al., Manifesto for Agile Software Development, 2001, agilemanifesto.org.*

## Equipa

| Membro | Responsabilidade | Tarefas concretas neste projecto |
|---|---|---|
| Rodolf | Product Owner e Developer | Define o Objectivo do Produto; escreve e ordena as issues e os critérios de aceitação; representa o coordenador de turno quando não há retorno (e fica escrito no `sprint-N.md`); decide o que se demonstra na revisão |
| Dalton | Scrum Master e Developer | Garante que o Scrum é compreendido e aplicado; facilita os eventos; vigia os limites de WIP; calcula as medidas de fluxo; cria a etiqueta `sprint-N`; ajuda a remover impedimentos |
| Ambos | Developers | Planeiam a Lista da Sprint, constroem o Incremento cumprindo a Definição de Pronto, revêem o código um do outro e adaptam o plano diariamente |

**Responsabilidades e não papéis.** O Scrum Guide 2020 usa o termo *accountabilities* (responsabilidades) em vez de papéis. Um papel sugere um cargo numa hierarquia, enquanto uma responsabilidade indica por que resultado cada pessoa responde. Numa equipa de duas pessoas, isto permite acumular: os dois são Developers e cada um responde também por uma outra parte, sem que um seja chefe do outro. Foi o que vivemos na Sprint 1: quando o computador do Dalton falhou, o Rodolf assumiu temporariamente issues dele, porque a responsabilidade de entregar o Incremento é da equipa e não de uma pessoa.

*Fonte: Schwaber e Sutherland, The Scrum Guide, 2020, secção «The Scrum Team», scrumguides.org.*

## Eventos

| Evento | Propósito | Participantes | Máximo no Guia (sprint de 1 mês) | Duração escolhida | O que sai do evento |
|---|---|---|---|---|---|
| Sprint | Contentor dos outros eventos; produz um Incremento | Equipa | 1 mês | 4 dias reais (a Sprint 1 ficou com 3 no quadro, por causa do atraso) | Incremento marcado com `sprint-N` |
| Planeamento | Definir porquê, o quê e como | Rodolf e Dalton | 8 h | 45 min, no 1.º dia | Sprint Goal e issues escolhidas no `sprint-N.md` |
| Daily | Inspeccionar o progresso e adaptar o plano | Rodolf e Dalton | 15 min | Escrita, até 10 min, 3 linhas por membro | Entrada diária no `sprint-N.md` |
| Revisão | Inspeccionar o Incremento com o coordenador | Equipa e coordenador (por demonstração) | 4 h | 30 min, no último dia | Demonstração, retorno e Lista do Produto ajustada |
| Retrospectiva | Melhorar o processo | Rodolf e Dalton | 3 h | 20 min, a seguir à revisão | Melhorias e secção «Desafio a vigiar» actualizada |

**Justificação.** Uma sprint de 4 dias corresponde a cerca de um quinto de um mês, o que daria 1h36 de planeamento, 48 min de revisão e 36 min de retrospectiva. Como somos duas pessoas com contacto diário, reduzimos ainda mais. A daily é escrita porque os dois conhecemos o trabalho um do outro e cada um regista o seu bloco no próprio dia. A revisão e a retrospectiva fazem-se na mesma sessão, mas com propósitos separados: a revisão olha para o produto e a retrospectiva olha para a forma de trabalhar. Na Sprint 1 o planeamento fez-se no 2.º dia por causa do atraso de arranque, e isso ficou registado.

*Fonte: Schwaber e Sutherland, The Scrum Guide, 2020, secção «Scrum Events», scrumguides.org.*

## Objectivo do Produto e Definição de Pronto

**Objectivo do Produto (Product Goal):**
Centralizar a gestão do coordenador de turno numa única aplicação web, eliminando a dispersão por cadernos e folhas de cálculo. A aplicação deve permitir registar ocorrências disciplinares complexas (com múltiplos alunos e testemunhas), acompanhar as medidas aplicadas e consultar o histórico dos alunos de forma rápida, segura e acessível.

**Objectivo da Sprint 1 (Sprint Goal):**
Ter o repositório, o quadro e o acordo de processo (`processo.md`) operacionais, os requisitos
iniciais e o modelo de dados definidos, e uma aplicação FastAPI a correr localmente com login
funcional ligado à base de dados escolhida.

**Definição de Pronto (Definition of Done - DoD):**
Um item do Sprint Backlog só é considerado "Pronto" (e conta como Incremento) quando:
1. O código está implementado e a aplicação corre localmente sem erros.
2. Cumpre todos os critérios de aceitação definidos na respectiva Issue.
3. O código foi revisto e aprovado por pelo menos um colega (Pull Request com merge).
4. Passa nos testes (quando aplicável) e não quebra funcionalidades anteriores.
5. Os dados de teste usados são fictícios (em conformidade com a Lei n.º 22/11).
6. A documentação associada (README, `processo.md` ou ficheiros da sprint) foi actualizada.
7. CI verde.
8. Um PR por issue (só os ficheiros da issue).
9. A página alterada foi aberta no browser, com o teclado e a 360 px.

**Porque cada artefacto tem um compromisso associado? (Baseado no Scrum Guide 2020)**
O Scrum Guide estabelece que cada artefacto contém um compromisso que lhe dá foco e valor:
* O **Product Backlog** compromete-se com o **Product Goal** (a visão de longo prazo), garantindo que a equipa não se perde em tarefas aleatórias.
* O **Sprint Backlog** compromete-se com o **Sprint Goal** (o objectivo de curto prazo), dando flexibilidade à equipa para ajustar as tarefas diárias desde que o objectivo da sprint seja cumprido.
* O **Incremento** compromete-se com a **Definição de Pronto (DoD)**, garantindo a qualidade e que o software está realmente utilizável.

**O que acontece se um item não cumprir a DoD no fim da sprint?**  
Se um item não cumprir a DoD, **não é apresentado na Sprint Review** como parte do Incremento. Em vez disso, o item regressa ao **Product Backlog** para ser reavaliado pelo Product Owner e re-priorizado numa sprint futura. O trabalho não é desperdiçado, mas reconhece-se formalmente que a funcionalidade ainda não está concluída.

## Regras do quadro

Para organizarmos o nosso dia a dia, usamos o GitHub Projects. O objetivo é simples: manter o trabalho a fluir sem nos atropelarmos.

O nosso quadro funciona de forma muito direta: o que está pronto a arrancar fica em Ready, o que estamos a desenvolver passa para In Progress, os Pull Requests à espera de revisão vão para In Review e, assim que o código estiver aceite e integrado (merged), passa a Done.

**As 3 práticas do Kanban aplicadas ao nosso quadro:**
1. **Visualizar o fluxo:** As colunas representam os estados reais do nosso trabalho.
2. **Limitar o WIP:** O quadro tem limites configurados (máx. 3 em In Progress; máx. 2 em In Review).
3. **Gerir o fluxo:** A regra "Ajudar os colegas vem primeiro" garante que os PRs não ficam parados à espera de revisão.

Para garantirmos foco e qualidade, temos algumas regras de ouro:
*   **Menos é mais:** Não queremos tarefas infinitas abertas ao mesmo tempo. A equipa só deve ter até 3 coisas em desenvolvimento em simultâneo (no máximo duas por pessoa) e apenas 2 Pull Requests a aguardar revisão.
*   **Ajudar os colegas vem primeiro:** Antes de puxares uma tarefa nova, vê se há algum PR pendente. A nossa prioridade é 'acabar o que começámos', por isso tentamos sempre rever o código dos colegas no próprio dia.
*   **Automatizar para não esquecer:** Quando abrires um PR, adiciona um simples `Closes #n` na descrição. Assim, quando o código for aprovado, a tarefa fecha-se sozinha no quadro.

*Fonte: Kanban Guide (2020).*

## Como combinamos o Scrum e o Kanban

Para gerir o nosso trabalho, usamos o Scrum para a estrutura de eventos e o Kanban para visualizar e controlar o fluxo.

| Elemento | Scrum | Kanban (GitHub Projects) |
|---|---|---|
| **Planeamento** | Sprint Planning define o Sprint Goal. | O quadro visualiza a capacidade em cada Iteration. |
| **Fluxo Diário** | A Daily Scrum sincroniza a equipa. | O limite de WIP (máx. 3 In Progress) impede o sobrecarregamento. |
| **Métricas** | Velocity (pontos/horas entregues por sprint). | Cycle Time e Throughput (medidos pelo tempo que o item passa no quadro). |
| **Inspeção** | Sprint Review e Retrospective. | O quadro mostra onde estão os gargalos (ex: muitos itens em Review). |

**Como se complementam na nossa equipa:** O Scrum dá-nos o ritmo (sprints de 4 dias) e os objetivos (Sprint Goal). O Kanban ajuda-nos a não começar mais trabalho do que aquele que conseguimos terminar, puxando o trabalho apenas quando há capacidade (Pull System), o que se refletiu na melhoria das estimativas na Sprint 3.

## Ferramentas

| Ferramenta | Porquê | Quem usa | Evidência |
|---|---|---|---|
| pytest | Testes automáticos | Rodolf e Dalton | `tests/`; execução no CI |
| ruff | Verificação de estilo e erros simples | Rodolf e Dalton | CI (`ruff check .`) |
| GitHub Actions | Executar ruff e pytest em cada PR | Rodolf e Dalton | Separador Actions; PR #57 |
| Tailwind CSS (CLI) | Compilar o CSS responsivo | Rodolf e Dalton | `app/static/css/app.css` |
| Mermaid (nativo do GitHub) | Diagramas versionados como texto | Rodolf | `docs/uml` |

## Regras de uso da IA

(Actividade 8 — Concluída na Sprint 4)

Seguimos as 4 regras estipuladas no enunciado para o uso de Inteligência Artificial:
1. **Verificação:** Todas as sugestões da IA (código ou texto) foram verificadas nas fontes oficiais (Scrum Guide, documentação do FastAPI, SQLAlchemy, etc.).
2. **Registo:** O uso da IA está registado no ficheiro [docs/ia.md](docs/ia.md), indicando a ferramenta, a finalidade e a parte do trabalho.
3. **Domínio individual:** Cada membro da equipa consegue explicar sozinho qualquer trecho de código ou decisão documental que tenha usado IA para ajudar a estruturar.
4. **Autoria do processo:** O processo ágil (commits, PRs, issues, gestão do quadro) foi realizado exclusivamente pelos membros do grupo.

*Fonte: Enunciado do Lab02 (página 4).*

## Desafio a vigiar

**Desafio actual (Sprint 5):** Gestão de dependências de hardware/infraestrutura externa, imprevistos pessoais e transição para a Cloud.

**O que aconteceu:** 
1. Na Sprint 1, o computador do Dalton avariou, bloqueando o caminho crítico (#9).
2. Na Sprint 2, a falta de familiaridade com as ferramentas atrasou o arranque.
3. Na Sprint 3, o posto de energia do bairro do Dalton queimou, deixando-o sem eletricidade durante 2 dias. O Rodolf assumiu o caminho crítico (#26) para não parar a sprint.
4. Na Sprint 4, o Dia 2 foi um dia nulo (imprevistos pessoais de ambos os membros). A equipa recuperou no Dia 3 com o Rodolf a assumir a issue #34 (Histórico do Aluno) e concluiu o MVP (Produto Mínimo Obrigatório) com um dia de antecedência.
5. Na Sprint 5, a configuração da base de dados no Supabase e o deploy na Vercel (transição de SQLite para PostgreSQL) exigiram um esforço extra de troubleshooting de dependências (`psycopg`) e gestão de variáveis de ambiente.

**Fundamentação teórica (Ahmad, Markkula & Oivo, 2013):**
O estudo indica que a adoção de métodos ágeis traz benefícios claros, como **maior satisfação da equipa e capacidade de adaptação a mudanças**. No entanto, aponta desafios, como a **dificuldade em manter um ritmo sustentável (sustainable pace)** quando há bloqueios externos, e a necessidade de uma **comunicação e colaboração intensas** para superar imprevistos.
*   **Decisão do grupo:** O desafio que escolhemos vigiar é a *dependência de infraestrutura externa* (falhas de hardware, rede) e a *ocorrência de imprevistos pessoais*.
*   **Acção concreta:** Implementámos a regra de "revezamento no caminho crítico". Se um membro ficar inoperacional por falha técnica ou motivos pessoais, o outro assume a issue prioritária imediatamente (como aconteceu com o #26 na Sprint 3 e com o #34 na Sprint 4), registando a alteração no `sprint-N.md`, em vez de deixar a equipa parada e comprometer o Sprint Goal.

**Limitação Conhecida (Sprint 5):** A filtragem de alunos por tutela exige uma alteração profunda na base de dados. A equipa decidiu manter a listagem global de alunos para garantir a estabilidade do MVP, documentando esta limitação em vez de introduzir um risco desnecessário a 48 horas da entrega.

*Fonte: Ahmad, Markkula e Oivo (2013). Kanban in software engineering: A systematic mapping study.*