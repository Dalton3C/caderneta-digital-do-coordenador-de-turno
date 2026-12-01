# Diagrama de casos de uso

Caderneta Digital do Coordenador de Turno. Legenda: **★** e fundo azul marcam os casos de uso do **produto mínimo** (os 5 módulos obrigatórios); a linha tracejada marca os **extras**, a ordenar nas sprints seguintes.

## Diagrama

```mermaid
flowchart LR
    ADM(("Administrador"))
    COO(("Coordenador<br/>de Turno"))
    PRO(("Professor ou<br/>Funcionário"))
    UA(("Utilizador<br/>autenticado"))
    SIS(("Sistema"))

    ADM -->|"é um"| UA
    COO -->|"é um"| UA
    PRO -->|"é um"| UA

    subgraph FRONT["Caderneta Digital (fronteira do sistema)"]
        subgraph M1["M1 · Autenticação e perfis"]
            UC01(["★ UC01 Autenticar-se<br/>e terminar sessão"])
            UC02(["UC02 Alterar<br/>palavra-passe"])
            UC03(["★ UC03 Gerir utilizadores<br/>e perfis"])
        end
        subgraph M2["M2 · Turmas e alunos"]
            UC04(["★ UC04 Gerir estrutura<br/>académica"])
            UC05(["★ UC05 Consultar turmas"])
            UC06(["★ UC06 Gerir alunos"])
            UC07(["★ UC07 Consultar alunos"])
        end
        subgraph M3["M3 · Ocorrências"]
            UC08(["★ UC08 Registar ocorrência"])
            UC09(["★ UC09 Associar<br/>vários alunos"])
            UC10(["UC10 Registar intervenientes<br/>e testemunhas"])
            UC11(["★ UC11 Consultar ocorrências"])
        end
        subgraph M4["M4 · Medidas"]
            UC12(["★ UC12 Registar medida"])
            UC13(["★ UC13 Acompanhar<br/>cumprimento"])
        end
        subgraph M5["M5 · Histórico"]
            UC14(["★ UC14 Consultar histórico<br/>do aluno"])
        end
        subgraph EX["Extras (a ordenar)"]
            UC15(["UC15 Gerir encarregados"])
            UC16(["UC16 Registar contacto<br/>com encarregado"])
            UC17(["UC17 Agendar reunião"])
            UC18(["UC18 Gerar relatório<br/>por turma"])
            UC19(["UC19 Enviar lembretes"])
        end
    end

    UA --- UC01
    UA --- UC02
    ADM --- UC03
    ADM --- UC04
    UA --- UC05
    ADM --- UC06
    COO --- UC06
    UA --- UC07
    COO --- UC08
    PRO --- UC08
    ADM --- UC11
    COO --- UC11
    PRO --- UC11
    COO --- UC12
    COO --- UC13
    ADM --- UC14
    COO --- UC14
    ADM --- UC15
    COO --- UC15
    COO --- UC16
    COO --- UC17
    ADM --- UC18
    COO --- UC18
    SIS --- UC19

    UC08 -.->|"«include»"| UC09
    UC10 -.->|"«extend»"| UC08

    classDef actor fill:#ffffff,stroke:#000000,stroke-width:2px,color:#000000;
    classDef minimo fill:#dbeafe,stroke:#1e3a8a,stroke-width:2px,color:#000000;
    classDef extra fill:#ffffff,stroke:#374151,stroke-dasharray:5 3,color:#000000;
    class ADM,COO,PRO,UA,SIS actor;
    class UC01,UC03,UC04,UC05,UC06,UC07,UC08,UC09,UC11,UC12,UC13,UC14 minimo;
    class UC02,UC10,UC15,UC16,UC17,UC18,UC19 extra;
```

**Como ler o diagrama.** «Utilizador autenticado» é um actor abstracto: os três perfis **são** um utilizador autenticado e herdam os seus casos de uso (por isso só ele aparece ligado a UC01, UC02, UC05 e UC07). `«include»` significa que o caso base **precisa** do outro (registar uma ocorrência obriga a associar pelo menos um aluno). `«extend»` significa que o caso é **opcional** e acrescenta algo ao base (os intervenientes são opcionais).

## Actores

| Actor | Descrição | Perfil em `docs/requisitos.md` |
|---|---|---|
| Administrador | Direcção ou administração: gere utilizadores e estrutura e vê tudo | Administrador/Direcção |
| Coordenador de Turno | Utilizador principal: ocorrências, medidas, contactos, reuniões e histórico | Coordenador de Turno |
| Professor ou Funcionário | Testemunha e regista factos; não vê contactos dos encarregados | Professor/Funcionário |
| Utilizador autenticado | Actor abstracto (generalização dos três perfis) | — |
| Sistema | Actor temporal: calcula os lembretes | — |

## Casos de uso

| Código | Caso de uso | Actores | Módulo | Mínimo | Descrição |
|---|---|---|:-:|:-:|---|
| UC01 | Autenticar-se e terminar sessão | Utilizador autenticado | M1 | ✔ | Entrar com e-mail e palavra-passe; sair |
| UC02 | Alterar palavra-passe | Utilizador autenticado | M1 | | Trocar a própria palavra-passe |
| UC03 | Gerir utilizadores e perfis | Administrador | M1 | ✔ | Criar, editar e desactivar utilizadores |
| UC04 | Gerir estrutura académica | Administrador | M2 | ✔ | Turnos, cursos, classes e turmas |
| UC05 | Consultar turmas | Utilizador autenticado | M2 | ✔ | Ver a lista de turmas |
| UC06 | Gerir alunos | Administrador, Coordenador | M2 | ✔ | Registar e editar alunos |
| UC07 | Consultar alunos | Utilizador autenticado | M2 | ✔ | Pesquisar alunos (o professor não vê contactos) |
| UC08 | Registar ocorrência | Coordenador, Professor | M3 | ✔ | Descrever o acontecimento |
| UC09 | Associar vários alunos | (incluído em UC08) | M3 | ✔ | Ligar um ou mais alunos à ocorrência |
| UC10 | Registar intervenientes e testemunhas | (extensão de UC08) | M3 | | Professores, funcionários e outros |
| UC11 | Consultar ocorrências | Administrador, Coordenador, Professor | M3 | ✔ | Todas, as do turno, ou só as suas |
| UC12 | Registar medida | Coordenador | M4 | ✔ | Medida e decisão por aluno da ocorrência |
| UC13 | Acompanhar cumprimento | Coordenador | M4 | ✔ | Estado e prazo das medidas |
| UC14 | Consultar histórico do aluno | Administrador, Coordenador | M5 | ✔ | Ocorrências, medidas e contactos do aluno |
| UC15 | Gerir encarregados | Administrador, Coordenador | extra | | Registar e associar a alunos |
| UC16 | Registar contacto com encarregado | Coordenador | extra | | Data, canal e resultado |
| UC17 | Agendar reunião | Coordenador | extra | | Marcar e acompanhar reuniões |
| UC18 | Gerar relatório por turma | Administrador, Coordenador | extra | | Ocorrências por turma e período |
| UC19 | Enviar lembretes | Sistema | extra | | Lembretes **dentro da aplicação** |

## Pedidos do coordenador → casos de uso

| Pedido do coordenador | Caso de uso |
|---|---|
| Gerir utilizadores e permissões | UC03 |
| Gerir turnos, cursos, classes e turmas | UC04 |
| Registar e consultar alunos | UC06, UC07 |
| Registar e associar encarregados | UC15 |
| Registar ocorrências escolares | UC08 |
| Associar vários alunos a uma ocorrência | UC09 |
| Descrever detalhadamente os acontecimentos | UC08 |
| Registar testemunhas e intervenientes | UC10 |
| Registar medidas e decisões | UC12 |
| Acompanhar o cumprimento das medidas | UC13 |
| Registar contactos com encarregados | UC16 |
| Agendar reuniões | UC17 |
| Enviar notificações e lembretes | UC19 (**alterado**: só dentro da aplicação; o envio real de SMS ou e-mail fica **rejeitado**) |
| Consultar o histórico individual dos alunos | UC14 |
| Gerar relatórios e indicadores | UC18 |

**Justificação da alteração:** o envio real de SMS ou e-mail exige fornecedores externos, tem custo e não é necessário para os cenários do enunciado. Os lembretes na aplicação cobrem a necessidade («a medida foi cumprida?», «já contactámos o encarregado?»).

## Cenários → casos de uso

| Cenário do enunciado | Casos de uso |
|---|---|
| 1. Discussão entre três alunos de turmas diferentes, com um professor e um funcionário como testemunhas | UC08, UC09, UC10 |
| 2. Uma semana depois: a medida foi cumprida? O encarregado foi contactado? | UC13, UC16 |
| 3. Fim do trimestre: resumo das ocorrências por turma | UC18 |

## Permissões por perfil

| Caso de uso | Administrador | Coordenador | Professor |
|---|:-:|:-:|:-:|
| UC03 Gerir utilizadores | ✔ | – | – |
| UC04 Gerir estrutura académica | ✔ | ver | ver |
| UC06 Gerir alunos | ✔ | ✔ | – |
| UC07 Consultar alunos | ✔ | ✔ | só dados básicos |
| UC08 Registar ocorrência | – | ✔ | ✔ |
| UC11 Consultar ocorrências | todas | do seu turno | só as que registou |
| UC12, UC13 Medidas | ver | ✔ | – |
| UC14 Histórico do aluno | ✔ | ✔ | – |
| UC15 a UC17 Encarregados, contactos, reuniões | ver | ✔ | – |
| UC18 Relatórios | ✔ | ✔ (seu turno) | – |

## Fluxo de autorização (como o sistema aplica os perfis)

```mermaid
sequenceDiagram
    actor U as Utilizador
    participant N as Navegador
    participant A as FastAPI (require_role)
    participant B as Base de dados
    U->>N: Abre /turmas/nova
    N->>A: GET /turmas/nova (cookie de sessão)
    A->>A: Lê o id da sessão assinada
    A->>B: Carrega o utilizador (activo? perfil?)
    B-->>A: Utilizador
    alt sem sessão ou utilizador inactivo
        A-->>N: 303 para /login
    else perfil não permitido
        A-->>N: 403 (sem permissão)
    else perfil permitido
        A-->>N: 200 (formulário)
    end
```