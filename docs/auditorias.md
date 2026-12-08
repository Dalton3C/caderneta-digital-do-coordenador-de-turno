# Auditoria de Acessibilidade e Usabilidade

## 1. Auditoria WCAG 2.2 (W3C) - Issue #39
Foram avaliados os seguintes critérios mínimos na interface:

| Critério | Implementação no Projeto | Estado |
|---|---|---|
| **Contraste de Cor** | Textos em cinza escuro sobre fundo branco (`text-gray-900` em `bg-white`) e botões com contraste adequado (`bg-blue-600` com `text-white`). | ✅ |
| **Uso exclusivo de Teclado** | Todos os links e botões têm a classe `focus:ring-2` do Tailwind. A navegação por `Tab` é possível em todos os formulários. | ✅ |
| **Texto Alternativo (Imagens)** | O ícone de aviso na página 403 tem `aria-hidden="true"`. O logo é texto puro (HTML). | ✅ |
| **Etiquetas em Formulários** | Todos os `<input>` e `<select>` têm o respetivo `<label for="...">`. | ✅ |
| **Mensagens de Erro** | Os erros de validação (ex: número de processo duplicado) explicam como corrigir e usam `role="alert"`. | ✅ |
| **Responsividade** | As tabelas usam `overflow-x-auto` e os layouts usam `grid` e `flex` adaptáveis. | ✅ |

## 2. Heurísticas de Nielsen (Usabilidade) - Issue #40
| Heurística | Aplicação no Projeto |
|---|---|
| **Visibilidade do Estado** | A barra azul no topo indica a página atual. O sistema mostra mensagens de sucesso (verde) e erro (vermelho). |
| **Consistência e Padrões** | Os botões de "Guardar" estão sempre à direita e "Cancelar" à esquerda. Os formulários têm o mesmo design. |
| **Prevenção de Erros** | Nos formulários de criação, os campos obrigatórios têm o atributo `required`. No registo de ocorrências, a seleção múltipla evita criar registos duplicados. |
| **Ajuda e Documentação** | O formulário de turmas tem instruções no placeholder (ex: `AAAA/AAAA`). O formulário de ocorrências tem a instrução "Pressiona Ctrl para selecionar vários". |