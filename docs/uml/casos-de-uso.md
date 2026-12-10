# Diagrama de Casos de Uso

## 1. Diagrama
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
        end
        subgraph M2["M2 · Turmas e alunos"]
            UC04(["★ UC04 Gerir estrutura<br/>académica"])
            UC05(["★ UC05 Consultar turmas"])
            UC06(["★ UC06 Gerir alunos"])
            UC07(["★ UC07 Consultar alunos"])
        end
        subgraph M3["M3 · Ocorrências"]
            UC08(["★ UC08 Registar ocorrência"])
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
    end

    UA --- UC01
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
    SIS --- UC13

    UC10 -.->|"«extend»"| UC08
```

## 2. Tabela de Casos de Uso (Passo 6)
| ID | Caso de uso | Actor | Requisitos (RF) | Regras de Negócio (RN) |
|---|---|---|---|---|
| UC01 | Autenticar-se e terminar sessão | Utilizador | RF01, RNF01 | - |
| UC04 | Gerir estrutura académica | Administrador | RF02 | - |
| UC05 | Consultar turmas | Utilizador | RF02 | - |
| UC06 | Gerir alunos | Adm, Coord | RF03 | - |
| UC07 | Consultar alunos | Utilizador | RF03 | - |
| UC08 | Registar ocorrência | Coord, Prof | RF04, RF05, RF06 | RN01 |
| UC11 | Consultar ocorrências | Todos | RF04 | RN01 |
| UC12 | Registar medida | Coordenador | RF08 | RN02 |
| UC13 | Acompanhar cumprimento | Coordenador | RF09 | - |
| UC14 | Consultar histórico do aluno | Adm, Coord | RF10, RF13 | RN03 |

## 3. Expressões Rejeitadas (Passo 6)
| Expressão rejeitada | Porque não é um caso de uso |
|---|---|
| Entrar no sistema | Ninguém entra no sistema só para entrar: é a condição para começar os outros casos de uso (é uma pré-condição). |
| Escolher aluno na lista | É apenas um passo dentro do caso de uso "Registar Ocorrência", não é um objetivo fim. |
| Gravar na base de dados | É o sistema a trabalhar por dentro, não é um objetivo do utilizador. |
| Calcular data de aplicação | É um passo automático do sistema dentro de "Registar Medida". |

## 4. Especificação de Caso de Uso (Passo 8)
*Escolhemos o UC08 por ser o centro do negócio e aplicar regras de negócio e extensões.*

| Campo | Descrição |
|---|---|
| **Identificador e nome** | UC08: Registar Ocorrência |
| **Actor principal** | Coordenador de Turno (ou Professor) |
| **Actores secundários** | Nenhum. |
| **Descrição breve** | O utilizador regista um incidente escolar, descrevendo os factos e associando os alunos envolvidos. |
| **Pré-condições** | O utilizador tem de estar autenticado no sistema. Os alunos envolvidos têm de estar previamente registados na base de dados. |
| **Fluxo principal** | 1. O utilizador seleciona a opção "Nova Ocorrência".<br>2. O sistema apresenta o formulário de registo.<br>3. O utilizador preenche o local, tipo, gravidade e a descrição detalhada.<br>4. O utilizador seleciona um ou mais alunos envolvidos na lista.<br>5. O sistema valida os dados (garante que pelo menos um aluno foi selecionado - RN01).<br>6. O sistema guarda a ocorrência associada ao utilizador que a registou e à data/hora atual.<br>7. O sistema apresenta uma mensagem de sucesso e redireciona para a lista de ocorrências. |
| **Fluxos alternativos** | 4a. O utilizador tenta submeter sem escolher alunos: o sistema bloqueia e mostra mensagem de erro (validação da RN01).<br>5a. O utilizador tenta aceder à página sem sessão iniciada: o sistema redireciona para a página de login (RNF01). |
| **Pós-condições** | A ocorrência fica registada no sistema, visível para o autor e para os coordenadores/admins. |
| **Regras de negócio** | RN01 (A ocorrência tem de ter pelo menos um aluno associado). |
| **Requisitos não funcionais** | RNF01 (Segurança), RNF03 (Acessibilidade do formulário). |