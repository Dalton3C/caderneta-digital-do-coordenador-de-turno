# Protótipo da Interface (Wireframes)

O protótipo de alta fidelidade foi construído diretamente em HTML/CSS/Tailwind. Abaixo estão os wireframes de baixa fidelidade para documentar a estrutura visual.

## 1. Ecrãs Já Implementados

### 1.1. Ecrã de Login
```text
+---------------------------------------------------+
|  [Logo] Caderneta Digital                         |
+---------------------------------------------------+
|                                                   |
|                 +-----------------------+         |
|                 |  Iniciar Sessão       |         |
|                 |                       |         |
|                 |  E-mail: [_________]  |         |
|                 |  Pass:   [_________]  |         |
|                 |                       |         |
|                 |  [ Entrar (Azul) ]    |         |
|                 +-----------------------+         |
|                                                   |
+---------------------------------------------------+
```

### 1.1. Ecrã de Login
```
+---------------------------------------------------+
| [Início] [Sair]                                   |
+---------------------------------------------------+
| Alunos                     [ + Novo Aluno ]       |
|                                                   |
| [ Pesquisar por nome... ] [ Filtrar ]             |
|                                                   |
| +-----------------------------------------------+ |
| | Nº Proc | Nome       | Turma    | Ações      | |
| |---------|------------|----------|------------| |
| | 2026001 | João Silva | INF10A   | Ver Perfil | |
| | 2026002 | Maria...   | INF10A   | Ver Perfil | |
| +-----------------------------------------------+ |
+---------------------------------------------------+
```

### 1.2. Lista de Alunos (Gestão)
```
+---------------------------------------------------+
| [Início] [Sair]                                   |
+---------------------------------------------------+
| Alunos                     [ + Novo Aluno ]       |
|                                                   |
| [ Pesquisar por nome... ] [ Filtrar ]             |
|                                                   |
| +-----------------------------------------------+ |
| | Nº Proc | Nome       | Turma    | Ações      | |
| |---------|------------|----------|------------| |
| | 2026001 | João Silva | INF10A   | Ver Perfil | |
| | 2026002 | Maria...   | INF10A   | Ver Perfil | |
| +-----------------------------------------------+ |
+---------------------------------------------------+
```

### 1.3. Detalhe da Ocorrência (Com Medidas)
```
+---------------------------------------------------+
| [Início] [Sair]                                   |
+---------------------------------------------------+
| < Voltar   Detalhe da Ocorrência #1               |
|                                                   |
| +---------------------------+ +-----------------+ |
| | Descrição do Acontecimento| | Informação      | |
| | O aluno X agrediu o Y...  | | Local: Pátio    | |
| |                           | | Gravidade: Alta | |
| | Registada por: Coordenador| | Alunos: João, M.| |
| +---------------------------+ +-----------------+ |
|                                                   |
| +-----------------------------------------------+ |
| | Medidas Aplicadas                             | |
| | [ Aluno X ] [ Advertência ] [ Data ] [Gravar] | |
| | - João: Advertência Verbal (Pendente)         | |
| +-----------------------------------------------+ |
+---------------------------------------------------+
```

## 2. Ecrãs Futuros (Planeados para a Sprint 5)
### 2.1. Dashboard de Relatórios
```
+---------------------------------------------------+
| [Início] [Sair]                                   |
+---------------------------------------------------+
| Relatórios e Indicadores                          |
|                                                   |
| [ Ocorrências por Turma (Gráfico de Barras) ]     |
|                                                   |
|  INF10A | ████████████ (12)                       |
|  INF11A | ██████ (6)                              |
|  ELE10A | ██ (2)                                  |
|                                                   |
| [ Exportar para CSV ]                             |
+---------------------------------------------------+
```

### 2.2. Gestão de Utilizadores (Admin)
```
+---------------------------------------------------+
| [Início] [Sair]                                   |
+---------------------------------------------------+
| Utilizadores                 [ + Novo Utilizador ]|
|                                                   |
| +-----------------------------------------------+ |
| | E-mail             | Perfil     | Estado      | |
| |--------------------|------------|-------------| |
| | admin@escola.pt    | Admin      | Ativo       | |
| | prof@escola.pt     | Professor  | Inativo     | |
| +-----------------------------------------------+ |
+---------------------------------------------------+
```