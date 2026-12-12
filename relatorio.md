<div style="text-align: center; margin-top: 100px;">
  <h1>INSTITUTO SUPERIOR POLITÉCNICO DE TECNOLOGIAS E CIÊNCIAS (ISPTEC)</h1>
  <h2>DEPARTAMENTO DE ENGENHARIAS E TECNOLOGIAS</h2>
  <h3>CURSO DE ENGENHARIA INFORMÁTICA</h3>
  <br><br><br><br>
  <h1>RELATÓRIO DE PROJETO PRÁTICO</h1>
  <h2>SISTEMA DE GESTÃO DE OCORRÊNCIAS: CADERNETA DIGITAL</h2>
  <br><br>
  <p>Trabalho elaborado para a avaliação da disciplina de Engenharia de Software I.</p>
  <br><br><br><br><br>
  <p><strong>Disciplina:</strong> Engenharia de Software I</p>
  <p><strong>Docente:</strong> Eng. Judson Paiva</p>
  <p><strong>Estudantes:</strong> Dalton Costa (20231175) e Rodolf Gouveia (20210247)</p>
  <br><br><br>
  <p>Luanda</p>
  <p>2026</p>
</div>

<div style="page-break-after: always;"></div>

## ÍNDICE

1. [INTRODUÇÃO](#1-introdução)<br>
2. [JUSTIFICATIVA](#2-justificativa)<br>
3. [OBJETIVOS](#3-objetivos)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.1. [Objetivo Geral](#31-objetivo-geral)<br>
&nbsp;&nbsp;&nbsp;&nbsp;3.2. [Objetivos Específicos](#32-objetivos-específicos)<br>
4. [DESENVOLVIMENTO E REQUISITOS](#4-desenvolvimento-e-requisitos)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.1. [Atores e Perfis de Utilizador](#41-atores-e-perfis-de-utilizador)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.2. [Requisitos Funcionais (RF) e Regras de Negócio (RN)](#42-requisitos-funcionais-rf-e-regras-de-negócio-rn)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.3. [Diagramas UML e Casos de Uso](#43-diagramas-uml-e-casos-de-uso)<br>
&nbsp;&nbsp;&nbsp;&nbsp;4.4. [Arquitetura do Sistema](#44-arquitetura-do-sistema)<br>
5. [IMPLEMENTAÇÃO TÉCNICA E GESTÃO ÁGIL](#5-implementação-técnica-e-gestão-ágil)<br>
&nbsp;&nbsp;&nbsp;&nbsp;5.1. [Segurança e Middlewares](#51-segurança-e-middlewares)<br>
&nbsp;&nbsp;&nbsp;&nbsp;5.2. [Integração Contínua e Testes](#52-integração-contínua-e-testes)<br>
&nbsp;&nbsp;&nbsp;&nbsp;5.3. [Execução das Sprints (Scrum)](#53-execução-das-sprints-scrum)<br>
&nbsp;&nbsp;&nbsp;&nbsp;5.4. [Uso de Inteligência Artificial (Actividade 8)](#54-uso-de-inteligência-artificial-actividade-8)<br>
6. [CONCLUSÃO](#6-conclusão)<br>
7. [REFERÊNCIAS](#7-referências)<br>
8. [ANEXOS](#8-anexos)<br>

<div style="page-break-after: always;"></div>

## 1. INTRODUÇÃO
Nas instituições de ensino médio técnico-profissional, os coordenadores de turno desempenham um papel importante na gestão e no acompanhamento dos alunos. Entre as suas responsabilidades encontram-se a identificação dos alunos, o contacto com os encarregados de educação, a gestão de ocorrências disciplinares, o acompanhamento das medidas tomadas e a organização de reuniões.

Acontece, porém, que estas atividades se encontram muitas vezes dispersas por cadernos, documentos, folhas de cálculo e comunicações informais, o que dificulta a organização, a consulta e o acompanhamento das informações.

O projeto "Caderneta Digital" foi desenvolvido no âmbito da unidade curricular de Engenharia de Software I para resolver este problema, criando uma aplicação web centralizada, segura e acessível. O desenvolvimento seguiu as diretrizes do Laboratório 02, utilizando métodos ágeis (Scrum e Kanban) e ferramentas modernas (Git, GitHub, FastAPI e Tailwind CSS).

## 2. JUSTIFICATIVA
A criação desta aplicação justifica-se pela necessidade urgente de digitalizar e centralizar a informação escolar. A gestão manual resulta em perda de histórico, dificuldade em cruzar dados (ex: gerar relatórios de ocorrências por turma) e falta de segurança no acesso à informação sensível. 

A "Caderneta Digital" resolve estas dores ao oferecer um sistema baseado em perfis (Administrador, Coordenador e Professor), onde as ocorrências podem ser registadas com múltiplos alunos (relação N:N), as medidas são acompanhadas e o histórico individual do aluno fica disponível de forma imediata e segura, cumprindo a Lei de Proteção de Dados (Lei n.º 22/11) ao usar apenas dados fictícios.

## 3. OBJETIVOS

### 3.1. Objetivo Geral
Desenvolver uma aplicação web funcional, responsiva e acessível para centralizar a gestão do coordenador de turno, permitindo o registo de ocorrências complexas, a aplicação de medidas e a consulta do histórico dos alunos, aplicando na prática os métodos ágeis Scrum e Kanban.

### 3.2. Objetivos Específicos
• Aplicar os quatro valores e doze princípios do Manifesto Ágil.
• Definir e executar o processo de desenvolvimento usando Scrum (sprints, eventos e artefactos) e Kanban (fluxo de trabalho e limites de WIP).
• Desenvolver o Produto Mínimo Obrigatório (MVP) composto por 5 módulos: Autenticação, Turmas/Alunos, Ocorrências, Medidas e Histórico.
• Garantir a qualidade e segurança do código através de testes automatizados (pytest) e Integração Contínua (GitHub Actions).
• Publicar a aplicação online (Vercel + Supabase), garantindo o acesso remoto à base de dados.

<div style="page-break-after: always;"></div>

## 4. DESENVOLVIMENTO E REQUISITOS

### 4.1. Atores e Perfis de Utilizador
O sistema foi desenhado para atender a três perfis humanos e um sistema:
*   **Administrador (Direção):** Gere utilizadores, configura a estrutura escolar (Turnos, Cursos, Classes, Turmas) e gera relatórios globais.
*   **Coordenador de Turno:** O utilizador principal. Regista ocorrências, aplica medidas, contacta encarregados e consulta históricos.
*   **Professor / Funcionário:** Regista ocorrências (como testemunha) e consulta dados básicos de alunos.
*   **Sistema:** Ator não humano, responsável por calcular lembretes e gerar notificações internas.

### 4.2. Requisitos Funcionais (RF) e Regras de Negócio (RN)
*   **RF01 a RF13:** Cobrem todas as ações desde o login (RF01), gestão de turmas (RF02), alunos (RF03), ocorrências (RF04-RF07), medidas (RF08-RF09) e histórico (RF10). *(Detalhamento completo em `docs/requisitos.md`).*
*   **RN01:** O professor só pode visualizar as ocorrências que ele próprio registou.
*   **RN02:** O coordenador só pode aplicar uma medida a um aluno que esteja associado à respetiva ocorrência.
*   **RN03:** O sistema guarda o histórico completo, não permitindo a eliminação de ocorrências (apenas a alteração de estado).

### 4.3. Diagramas UML e Casos de Uso
*   **Diagrama de Casos de Uso:** Identificámos 14 casos de uso essenciais. A maior complexidade reside nas relações entre eles.
    *   `<<include>>`: O caso de uso **UC08 (Registar Ocorrência)** obriga a que o utilizador execute o **UC09 (Associar vários alunos)**, pois uma ocorrência não existe sem alunos associados.
    *   `<<extend>>`: O caso de uso **UC10 (Registar intervenientes e testemunhas)** estende o **UC08**, pois é uma ação opcional que acrescenta informação ao registo principal.
*   **Diagrama de Classes:** Destaca-se a classe `Utilizador` (com perfis) e a associação N:N entre `Ocorrencia` e `Aluno` através da classe intermédia `OcorrenciaAluno`.
*   **Modelo de Dados:** O domínio é fortemente relacional. A tabela `medida` possui uma chave estrangeira composta (`ocorrencia_id`, `aluno_id`) que garante, ao nível da base de dados, a integridade referencial (RN02).
*   *(Os diagramas completos encontram-se no Anexo A deste relatório).*

### 4.4. Arquitetura do Sistema
O sistema foi estruturado para promover o baixo acoplamento (Padrão MVC adaptado):
1.  **Camada de Modelo (app/models):** Classes SQLAlchemy (ORM) mapeadas para o PostgreSQL (no Supabase) em produção e SQLite localmente.
2.  **Camada de Controladores/Rotas (app/routers):** Endpoints do FastAPI que validam as permissões (através da dependência customizada `require_role`) e processam os formulários.
3.  **Camada de Apresentação (app/templates):** Templates Jinja2 renderizados no servidor e estilizados com Tailwind CSS, garantindo responsividade (Mobile-First) e acessibilidade (WCAG 2.2).

<div style="page-break-after: always;"></div>

## 5. IMPLEMENTAÇÃO TÉCNICA E GESTÃO ÁGIL

### 5.1. Segurança e Middlewares
Para garantir a segurança (RNF01), implementámos um **Middleware ASGI customizado** para proteção contra ataques CSRF (Cross-Site Request Forgery). Todos os formulários POST recebem um token síncrono que é validado no backend. As palavras-passe são protegidas com hashing forte (`bcrypt`), nunca sendo guardadas em texto limpo.

### 5.2. Integração Contínua e Testes
A qualidade do código foi garantida com uma pipeline de CI/CD (GitHub Actions). A cada Pull Request, o sistema executa automaticamente:
*   **`ruff`**: Verificação de estilo e formatação do código Python.
*   **`pytest`**: Execução da suite de testes. O projeto terminou com **47 testes** (cobrindo autenticação, permissões, CRUDs e N:N), todos com sucesso.

### 5.3. Execução das Sprints (Scrum)
*   **Sprint 1 (24-27/11):** Fundações. Criação do esqueleto FastAPI e documentação inicial (ADRs).
*   **Sprint 2 (28/11-01/12):** Autenticação, Layout base e Estrutura Académica (Turmas).
*   **Sprint 3 (02-05/12):** Ocorrências N:N, Alunos e Medidas. *(Nota: Esta sprint foi marcada por uma falha de energia no bairro do Dalton, que o Rodolf superou assumindo o caminho crítico).*
*   **Sprint 4 (06-09/12):** Histórico, Permissões de Ocorrências e Auditorias de Acessibilidade.
*   **Sprint 5 (10-13/12):** Publicação Online (Supabase + Vercel), Painel Admin e Relatório Final.

### 5.4. Uso de Inteligência Artificial (Actividade 8)
A IA foi usada como copiloto. Para validar a sua utilidade, questionámos a IA sobre o "Propósito do Sprint Planning". A IA deu uma resposta incompleta (focada apenas no "o quê"). Ao verificarmos o **Scrum Guide (2020)**, percebemos que o evento deve responder a três tópicos: *Why* (valor), *What* (itens) e *How* (trabalho). Ajustámos as nossas reuniões para cobrir estes três pontos. O registo completo está no ficheiro `docs/ia.md`.

<div style="page-break-after: always;"></div>

## 6. CONCLUSÃO
O projeto permitiu consolidar os conhecimentos de Engenharia de Software, passando da teoria (Scrum, Kanban) para a prática. A implementação do sistema atingiu 100% do Produto Mínimo Obrigatório exigido, destacando-se a criação de uma arquitetura limpa (FastAPI + SQLAlchemy), a forte componente de segurança e a publicação online funcional.

**Principais dificuldades encontradas:** A gestão de imprevistos (falhas de hardware e energia) testou a resiliência da equipa. A transição da base de dados local (SQLite) para a cloud (PostgreSQL/Supabase) exigiu uma configuração cuidada das dependências (`psycopg`) para a Vercel.

O sistema está apto a ser expandido. Trabalhos futuros incluem a gestão completa de encarregados de educação (Módulo extra) e a geração de relatórios em PDF (já planeados no Product Backlog).

<div style="page-break-after: always;"></div>

## 7. REFERÊNCIAS

AHMAD, M. O.; MARKKULA, J.; OIVO, M. **Kanban in software engineering: A systematic mapping study**. Journal of Systems and Software, v. 96, p. 1-20, 2014.

BECK, K. et al. **Manifesto for Agile Software Development**. 2001. Disponível em: <https://agilemanifesto.org/>. Acesso em: 24 nov. 2026.

NIELSEN, J. **10 Usability Heuristics for User Interface Design**. Nielsen Norman Group, 1994. Disponível em: <https://www.nngroup.com/articles/ten-usability-heuristics/>. Acesso em: 20 nov. 2026.

SCHWABER, K.; SUTHERLAND, J. **The Scrum Guide**. 2020. Disponível em: <https://scrumguides.org/>. Acesso em: 24 nov. 2026.

SOMMERVILLE, I. **Software Engineering**. 10. ed. Harlow: Pearson, 2016.

W3C. **Web Content Accessibility Guidelines (WCAG) 2.2**. 2023. Disponível em: <https://www.w3.org/TR/WCAG22/>. Acesso em: 20 nov. 2026.

<div style="page-break-after: always;"></div>

## 8. ANEXOS

### Anexo A: Evidências Visuais (Sprints e Aplicação)

**1. Quadro Kanban no GitHub Projects (Fim da Sprint 1)**
<img src="./docs/evidencias/sprint-1/d4-quadro-fim-sprint.png" alt="Quadro Sprint 1" style="width: 100%; max-width: 800px; border: 1px solid #ccc;" />

**2. Página de Gestão de Turmas (Sprint 2)**
<img src="./docs/evidencias/sprint-2/d4-app-turmas.png" alt="Turmas" style="width: 100%; max-width: 800px; border: 1px solid #ccc;" />

**3. Detalhe de Ocorrência com Medidas (Sprint 3)**
<img src="./docs/evidencias/sprint-3/d4-medidas-form.png" alt="Medidas" style="width: 100%; max-width: 800px; border: 1px solid #ccc;" />

**4. Página de Histórico do Aluno (Sprint 4)**
<img src="./docs/evidencias/sprint-4/d4-historico-aluno.png" alt="Historico" style="width: 100%; max-width: 800px; border: 1px solid #ccc;" />

**5. Aplicação Publicada Online (Vercel)**
<img src="./docs/evidencias/sprint-5/d2-vercel-online.png" alt="Vercel" style="width: 100%; max-width: 800px; border: 1px solid #ccc;" />

### Anexo B: Diagrama de Casos de Uso e Modelo de Dados
*(Os diagramas podem ser visualizados no repositório GitHub, ficheiros `docs/uml/casos-de-uso.md` e `docs/modelo-dados.md`)*

### Anexo C: Relatório de Testes (Extrato do terminal)
```text
========================================= test session starts =========================================
platform win32 -- Python 3.13.1, pytest-9.2.0, pluggy-1.7.0
rootdir: C:\Users\mromm\Documents\developer\Eng Software 1\teste\caderneta-digital-do-coordenador-de-turno
configfile: pyproject.toml
testpaths: tests
plugins: anyio-4.16.0, Faker-40.63.0
collected 47 items                                                                                                       

tests\test_alunos.py ....                                                                                          [  8%]
tests\test_auth.py .....                                                                                           [ 19%]
tests\test_estrutura.py .......                                                                                    [ 34%]
tests\test_estrutura_modelos.py ...                                                                                [ 40%]
tests\test_health.py .                                                                                             [ 42%]
tests\test_medidas.py ..                                                                                           [ 46%]
tests\test_novos_cruds.py .........                                                                                [ 65%]
tests\test_ocorrencias.py ........                                                                                 [ 82%]
tests\test_permissoes.py ....                                                                                      [ 91%]
tests\test_utilizador.py ....                                                                                      [100%]

========================================== warnings summary ===========================================
.venv\Lib\site-packages\fastapi\testclient.py:1
  C:\Users\mromm\Documents\developer\Eng Software 1\teste\caderneta-digital-do-coordenador-de-turno\.venv\Lib\site-packages\fastapi\testclient.py:1: StarletteDeprecationWarning: Using `httpx` with `starlette.testclient` is deprecated; install `httpx2` instead.
    from starlette.testclient import TestClient as TestClient  # noqa

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=================================== 47 passed, 1 warning in 26.69s ====================================
```