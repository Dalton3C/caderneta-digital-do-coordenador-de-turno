# Modelo de dados v1

Base de dados relacional (PostgreSQL no Supabase; SQLite local, com `PRAGMA foreign_keys=ON`). Decisão: ADR-001. Estrutura académica normalizada: ADR-004.

## Diagrama entidade-relação

```mermaid
erDiagram
    TURNO ||--o{ TURMA : "tem"
    CURSO ||--o{ TURMA : "tem"
    CLASSE ||--o{ TURMA : "tem"
    TURMA ||--o{ ALUNO : "inclui"
    TURNO |o--o{ UTILIZADOR : "coordenado por (planeado)"
    UTILIZADOR ||--o{ OCORRENCIA : "regista"
    OCORRENCIA ||--|{ OCORRENCIA_ALUNO : "envolve"
    ALUNO ||--o{ OCORRENCIA_ALUNO : "participa"
    OCORRENCIA ||--o{ INTERVENIENTE : "tem"
    OCORRENCIA_ALUNO ||--o{ MEDIDA : "origina (FK composta)"
    UTILIZADOR ||--o{ MEDIDA : "decide"
    ALUNO ||--o{ ALUNO_ENCARREGADO : "tem"
    ENCARREGADO ||--o{ ALUNO_ENCARREGADO : "tem"
    ALUNO ||--o{ CONTACTO : "é assunto de"
    ENCARREGADO ||--o{ CONTACTO : "é contactado em"
    OCORRENCIA |o--o{ CONTACTO : "motiva"
    UTILIZADOR ||--o{ CONTACTO : "regista"
    ALUNO ||--o{ REUNIAO : "é tema de"
    ENCARREGADO |o--o{ REUNIAO : "participa em"
    OCORRENCIA |o--o{ REUNIAO : "motiva"
    UTILIZADOR ||--o{ REUNIAO : "marca"

    UTILIZADOR {
        int id PK
        string nome
        string email UK
        string password_hash "bcrypt"
        string perfil "admin, coordenador ou professor"
        boolean activo
        datetime criado_em
        int turno_id FK "planeado"
    }
    TURNO {
        int id PK
        string nome UK
    }
    CURSO {
        int id PK
        string nome UK
    }
    CLASSE {
        int id PK
        string designacao UK
    }
    TURMA {
        int id PK
        string nome "único com ano_lectivo"
        string ano_lectivo "AAAA/AAAA"
        int turno_id FK
        int curso_id FK
        int classe_id FK
    }
    ALUNO {
        int id PK
        string numero_processo UK
        string nome
        date data_nascimento
        string genero
        int turma_id FK
        boolean activo
    }
    ENCARREGADO {
        int id PK
        string nome
        string telefone
        string email
    }
    ALUNO_ENCARREGADO {
        int aluno_id PK, FK
        int encarregado_id PK, FK
        string parentesco
        boolean principal
    }
    OCORRENCIA {
        int id PK
        datetime data_hora
        string local
        string tipo
        string gravidade
        text descricao
        string estado
        int registada_por FK
        datetime criado_em
    }
    OCORRENCIA_ALUNO {
        int ocorrencia_id PK, FK
        int aluno_id PK, FK
        string papel "autor, vitima ou envolvido"
        text observacao
    }
    INTERVENIENTE {
        int id PK
        int ocorrencia_id FK
        string nome
        string tipo "testemunha, professor, funcionario ou outro"
        string funcao
        text depoimento
    }
    MEDIDA {
        int id PK
        int ocorrencia_id FK "FK composta"
        int aluno_id FK "FK composta"
        string tipo
        text descricao
        int decidida_por FK
        date data_aplicacao
        date prazo
        string estado
        date data_cumprimento
        text observacoes
    }
    CONTACTO {
        int id PK
        int aluno_id FK
        int encarregado_id FK
        int ocorrencia_id FK
        datetime data_hora
        string canal
        text resumo
        string resultado
        int registado_por FK
    }
    REUNIAO {
        int id PK
        string titulo
        datetime data_hora
        string local
        int aluno_id FK
        int encarregado_id FK
        int ocorrencia_id FK
        string estado
        text notas
        int marcada_por FK
    }
```

## Decisões de desenho que o diagrama mostra

- **N:N entre ocorrência e aluno** (`ocorrencia_aluno`, chave primária composta): uma ocorrência envolve vários alunos e um aluno aparece em várias ocorrências. Decisão ADR-006.
- **Chave estrangeira composta em `medida`**: `(ocorrencia_id, aluno_id)` aponta para `ocorrencia_aluno`, por isso **só se pode aplicar uma medida a um aluno que está associado àquela ocorrência**. A base de dados garante-o, não o código.
- **Estrutura académica normalizada** (`turno`, `curso`, `classe`, `turma`): sem grafias repetidas e com relatórios por turno, curso e classe. ADR-004.
- **Lembretes sem tabela**: são calculados (medidas com prazo próximo, reuniões de amanhã) e mostrados no painel.
- **`utilizador.turno_id`**: planeado para a issue #31 (o coordenador só vê o seu turno).

## Dicionário de dados

| Tabela | Coluna | Tipo | Restrições | Notas |
|---|---|---|---|---|
| utilizador | id | inteiro | PK | |
| utilizador | nome | texto (120) | obrigatório | |
| utilizador | email | texto (255) | único, índice | |
| utilizador | password_hash | texto (255) | obrigatório | hash bcrypt; nunca a palavra-passe |
| utilizador | perfil | texto (20) | CHECK | `admin`, `coordenador`, `professor` |
| utilizador | activo | booleano | por defeito verdadeiro | desactivar em vez de apagar |
| utilizador | criado_em | data e hora | por defeito agora | |
| utilizador | turno_id | inteiro | FK → turno, opcional | planeado (#31) |
| turno | id, nome | inteiro, texto (40) | PK; nome único | Manhã, Tarde, Noite |
| curso | id, nome | inteiro, texto (120) | PK; nome único | |
| classe | id, designacao | inteiro, texto (20) | PK; designação única | 10.ª a 13.ª |
| turma | id | inteiro | PK | |
| turma | nome | texto (40) | obrigatório | único **com** `ano_lectivo` |
| turma | ano_lectivo | texto (9) | formato AAAA/AAAA | anos consecutivos |
| turma | turno_id, curso_id, classe_id | inteiro | FK obrigatórias | |
| aluno | id | inteiro | PK | |
| aluno | numero_processo | texto (20) | único | |
| aluno | nome | texto (120) | obrigatório | dados **fictícios** |
| aluno | data_nascimento | data | obrigatório | |
| aluno | genero | texto (20) | opcional | |
| aluno | turma_id | inteiro | FK → turma, obrigatória | |
| aluno | activo | booleano | por defeito verdadeiro | |
| encarregado | id | inteiro | PK | |
| encarregado | nome | texto (120) | obrigatório | |
| encarregado | telefone | texto (30) | obrigatório | |
| encarregado | email | texto (255) | opcional | |
| aluno_encarregado | aluno_id, encarregado_id | inteiro | PK composta, FK | |
| aluno_encarregado | parentesco | texto (40) | obrigatório | |
| aluno_encarregado | principal | booleano | por defeito falso | |
| ocorrencia | id | inteiro | PK | |
| ocorrencia | data_hora | data e hora | obrigatório | quando aconteceu |
| ocorrencia | local | texto (120) | obrigatório | |
| ocorrencia | tipo | texto (30) | CHECK | valores a validar com o coordenador |
| ocorrencia | gravidade | texto (15) | CHECK | `leve`, `grave`, `muito_grave` |
| ocorrencia | descricao | texto longo | obrigatório | descrição detalhada |
| ocorrencia | estado | texto (20) | CHECK | `aberta`, `em_acompanhamento`, `concluida` |
| ocorrencia | registada_por | inteiro | FK → utilizador | |
| ocorrencia | criado_em | data e hora | por defeito agora | |
| ocorrencia_aluno | ocorrencia_id, aluno_id | inteiro | PK composta, FK | |
| ocorrencia_aluno | papel | texto (20) | CHECK | `autor`, `vitima`, `envolvido` |
| ocorrencia_aluno | observacao | texto longo | opcional | |
| interveniente | id | inteiro | PK | |
| interveniente | ocorrencia_id | inteiro | FK obrigatória | |
| interveniente | nome | texto (120) | obrigatório | |
| interveniente | tipo | texto (20) | CHECK | `testemunha`, `professor`, `funcionario`, `outro` |
| interveniente | funcao, depoimento | texto | opcionais | |
| medida | id | inteiro | PK | |
| medida | ocorrencia_id, aluno_id | inteiro | **FK composta** → ocorrencia_aluno | |
| medida | tipo | texto (30) | CHECK | a validar com o coordenador |
| medida | descricao | texto longo | obrigatório | |
| medida | decidida_por | inteiro | FK → utilizador | |
| medida | data_aplicacao | data | obrigatório | |
| medida | prazo | data | opcional | alimenta os lembretes |
| medida | estado | texto (20) | CHECK | `pendente`, `em_cumprimento`, `cumprida`, `nao_cumprida` |
| medida | data_cumprimento, observacoes | data, texto | opcionais | |
| contacto | id | inteiro | PK | |
| contacto | aluno_id, encarregado_id | inteiro | FK obrigatórias | |
| contacto | ocorrencia_id | inteiro | FK, opcional | |
| contacto | data_hora | data e hora | obrigatório | |
| contacto | canal | texto (20) | CHECK | `telefone`, `presencial`, `whatsapp`, `outro` |
| contacto | resumo | texto longo | obrigatório | |
| contacto | resultado | texto (120) | opcional | |
| contacto | registado_por | inteiro | FK → utilizador | |
| reuniao | id | inteiro | PK | |
| reuniao | titulo, local | texto (120) | obrigatórios | |
| reuniao | data_hora | data e hora | obrigatório | |
| reuniao | aluno_id | inteiro | FK obrigatória | |
| reuniao | encarregado_id, ocorrencia_id | inteiro | FK, opcionais | |
| reuniao | estado | texto (20) | CHECK | `agendada`, `realizada`, `cancelada` |
| reuniao | notas | texto longo | opcional | |
| reuniao | marcada_por | inteiro | FK → utilizador | |

Os valores de `tipo` (ocorrência e medida) são **propostos**: valida-os com o coordenador antes de os fixar.

## Estados (regras do negócio)

```mermaid
stateDiagram-v2
    direction LR
    state "Em cumprimento" as EmCumprimento
    state "Não cumprida" as NaoCumprida
    [*] --> Pendente
    Pendente --> EmCumprimento : iniciar
    Pendente --> Cancelada : anular
    EmCumprimento --> Cumprida : confirmar cumprimento
    EmCumprimento --> NaoCumprida : prazo ultrapassado
    NaoCumprida --> EmCumprimento : reabrir
    Cumprida --> [*]
    Cancelada --> [*]
```

Se acrescentares o estado `cancelada`, o `CHECK` da coluna `medida.estado` também o tem de aceitar. A tabela acima ainda não o inclui, e tens de decidir: ou o aceitas nos dois sítios ou apagas-o do diagrama.

```mermaid
stateDiagram-v2
    direction LR
    state "Em acompanhamento" as EmAcompanhamento
    [*] --> Aberta
    Aberta --> EmAcompanhamento : medida registada
    EmAcompanhamento --> Concluida : todas as medidas cumpridas
    Concluida --> [*]
```

## Estado de implementação

| Tabelas | Estado |
|---|---|
| utilizador | Implementada (#10) |
| turno, curso, classe, turma | PR #72 (#21) |
| aluno | Sprint 3, primeiro dia (#22) |
| ocorrencia, ocorrencia_aluno, interveniente, medida | Sprint 3 |
| encarregado, aluno_encarregado, contacto, reuniao | Sprint 4 |

## Diagrama de classes (opcional)

```mermaid
classDiagram
    class Utilizador {
        id
        nome
        email
        perfil
        activo
    }
    class Turma {
        id
        nome
        ano_lectivo
    }
    class Aluno {
        id
        numero_processo
        nome
        data_nascimento
    }
    class Encarregado {
        id
        nome
        telefone
    }
    class Ocorrencia {
        id
        data_hora
        local
        tipo
        gravidade
        estado
    }
    class OcorrenciaAluno {
        papel
        observacao
    }
    class Interveniente {
        nome
        tipo
        depoimento
    }
    class Medida {
        tipo
        descricao
        prazo
        estado
    }
    class Contacto {
        data_hora
        canal
        resumo
    }
    class Reuniao {
        titulo
        data_hora
        estado
    }
    Turma "1" --> "*" Aluno : inclui
    Aluno "*" --> "*" Encarregado : tem
    Ocorrencia "1" --> "1..*" OcorrenciaAluno : envolve
    Aluno "1" --> "*" OcorrenciaAluno : participa
    Ocorrencia "1" --> "*" Interveniente : tem
    OcorrenciaAluno "1" --> "*" Medida : origina
    Utilizador "1" --> "*" Ocorrencia : regista
    Aluno "1" --> "*" Contacto : é assunto de
    Encarregado "1" --> "*" Contacto : é contactado em
    Aluno "1" --> "*" Reuniao : é tema de
```
