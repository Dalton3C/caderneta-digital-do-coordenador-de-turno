# Documento de Requisitos: Caderneta Digital

## 1. Actores e Perfis de Utilizador
| Actor | Tipo | Perfil em `docs/requisitos.md` | O que quer fazer com o sistema |
|---|---|---|---|
| Administrador (Direção) | Humano | Administrador | Gerir utilizadores, configurar a estrutura escolar e ver relatórios globais. |
| Coordenador de Turno | Humano | Coordenador | Registar ocorrências, aplicar medidas, contactar encarregados e consultar históricos. |
| Professor / Funcionário | Humano | Professor | Registar ocorrências (como testemunha) e consultar dados básicos de alunos. |
| Sistema | Sistema | - | Calcular lembretes de prazos e gerar notificações internas. |

## 2. Requisitos Funcionais (RF)
*Formato: "O sistema deve permitir que <quem> <faça o quê>".*

| ID | Requisito funcional | De onde veio (Enunciado) |
|---|---|---|
| RF01 | O sistema deve permitir que o utilizador faça login com e-mail e palavra-passe. | "Gerir utilizadores e permissões" |
| RF02 | O sistema deve permitir que o Administrador faça a gestão de turnos, cursos, classes e turmas. | "Gerir turnos, cursos, classes e turmas" |
| RF03 | O sistema deve permitir que o Coordenador registe e consulte alunos. | "Registar e consultar alunos" |
| RF04 | O sistema deve permitir que o Coordenador registe ocorrências escolares. | "Registar ocorrências escolares" |
| RF05 | O sistema deve permitir que o Coordenador associe vários alunos a uma ocorrência. | "Associar vários alunos a uma ocorrência" |
| RF06 | O sistema deve permitir que o Coordenador descreva detalhadamente os acontecimentos. | "Descrever detalhadamente os acontecimentos" |
| RF07 | O sistema deve permitir que o Coordenador registe testemunhas e intervenientes. | "Registar testemunhas e intervenientes" |
| RF08 | O sistema deve permitir que o Coordenador registe medidas e decisões. | "Registar medidas e decisões" |
| RF09 | O sistema deve permitir que o Coordenador acompanhe o cumprimento das medidas. | "Acompanhar o cumprimento das medidas" |
| RF10 | O sistema deve permitir que o Coordenador consulte o histórico individual dos alunos. | "Consultar o histórico individual dos alunos" |
| RF11 | O sistema deve permitir que o Coordenador registe contactos com encarregados. | "Registar contactos com encarregados" |
| RF12 | O sistema deve permitir que o Coordenador agende reuniões. | "Agendar reuniões" |
| RF13 | O sistema deve permitir que o Administrador gere relatórios e indicadores. | "Gerar relatórios e indicadores" |

## 3. Requisitos Não Funcionais (RNF)
*Famílias: De produto, Organizacional, Externo. Devem ser mensuráveis.*

| ID | Requisito não funcional | Família | De onde veio |
|---|---|---|---|
| RNF01 | O sistema deve ter autenticação por palavra-passe e controlo de acessos (cada perfil só vê o que lhe compete). | De produto (Segurança) | "Segurança mínima: autenticação e acesso por perfil" |
| RNF02 | A interface deve adaptar-se a ecrãs de computador e de telemóvel (responsiva). | De produto (Usabilidade) | "Solução web que possa ser usada no computador e no telemóvel" |
| RNF03 | A interface deve cumprir as WCAG 2.2 (contraste, uso exclusivo por teclado, texto alternativo). | De produto (Acessibilidade) | "A interface deve seguir as regras de usabilidade e acessibilidade" |
| RNF04 | A aplicação deve executar localmente a partir do código do repositório (sem depender de internet para testes offline). | Organizacional | "A aplicação deve executar localmente a partir do código do repositório" |
| RNF05 | Todos os dados pessoais usados na demonstração/publicação devem ser fictícios. | Externo (Legal) | "Lei n.º 22/11, de 17 de Junho (Lei da Protecção de Dados Pessoais)" |

## 4. Regras de Negócio (RN)
| ID | Regra de negócio |
|---|---|
| RN01 | O professor só pode visualizar as ocorrências que ele próprio registou. |
| RN02 | O coordenador só pode aplicar uma medida a um aluno que esteja associado à respetiva ocorrência. |
| RN03 | O sistema deve guardar o histórico completo de ocorrências do aluno, não permitindo a sua eliminação (apenas arquivo). |

## 5. Histórias de Utilizador (Ágil/Scrum)
*(Nota: Mantidas para o processo de desenvolvimento Scrum, mas os requisitos formais estão nas secções acima).*
*   **US01 (Módulo 1):** Como Coordenador, quero fazer login com as minhas credenciais, para aceder ao sistema de forma segura.
*   **US02 (Módulo 2):** Como Coordenador, quero registar e consultar turmas e os seus alunos...
*   **US03 (Módulo 3):** Como Coordenador, quero registar uma ocorrência com vários alunos...
*   **US04 (Módulo 4):** Como Coordenador, quero aplicar uma medida a um aluno...
*   **US05 (Módulo 5):** Como Coordenador, quero consultar o histórico do aluno...

## 6. Limitações Conhecidas (Gestão de Risco)
- **Filtragem de Turmas/Alunos por Tutela:** A filtragem de turmas e alunos por tutela (turno do coordenador / turma do professor) requer uma evolução do modelo de dados (tabela de associação N:N entre Utilizador e Turma). A restrição de segurança foi implementada com sucesso nas Ocorrências (o professor só vê as suas). No entanto, a listagem global de alunos e turmas mantém-se para não comprometer a entrega do MVP, estando prevista a sua refinação para versões futuras.