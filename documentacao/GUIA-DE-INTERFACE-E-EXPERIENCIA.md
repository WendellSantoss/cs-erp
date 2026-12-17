# Guia de interface e experiência do CS-ERP

Este documento registra as diretrizes visuais aplicadas à interface web do CS-ERP. O objetivo é manter uma experiência consistente entre os módulos, sem transformar animações e efeitos em obstáculos para o trabalho diário.

## Princípios

- **Clareza operacional:** títulos, ações principais e estados devem ser fáceis de localizar.
- **Consistência:** botões, campos, cartões, tabelas e indicadores devem manter padrões compartilhados.
- **Feedback:** interações devem apresentar estados visuais de foco, seleção, hover, carregamento e indisponibilidade.
- **Responsividade:** os painéis devem continuar utilizáveis em telas menores, com tabelas roláveis e navegação adaptável.
- **Acessibilidade:** foco de teclado visível, contraste adequado e respeito à preferência de redução de movimento do sistema operacional.
- **Discrição:** transições curtas ajudam a orientar; animações contínuas e efeitos excessivos devem ser evitados.

## Identidade visual

A interface utiliza uma base neutra para leitura prolongada, azul para ações e estados de seleção, superfícies claras para conteúdo e uma navegação escura para separar a área de trabalho. Bordas suaves, sombras discretas e cantos consistentes ajudam a estabelecer hierarquia sem competir com os dados.

## Componentes e padrões

### Navegação
- A navegação lateral diferencia claramente o item ativo.
- O menu móvel deve permitir abertura e fechamento sem ocultar o conteúdo de forma permanente.
- O cabeçalho permanece visível durante a rolagem para preservar o contexto da tela.

### Cartões e indicadores
- Indicadores resumem informações; não substituem relatórios detalhados.
- Cartões podem apresentar elevação discreta ao passar o ponteiro.
- Conteúdo importante deve permanecer legível sem depender de cor ou animação.

### Formulários
- Rótulos devem permanecer visíveis.
- Campos em foco recebem realce e contorno perceptível.
- Ações de confirmação e cancelamento devem ser visualmente distintas.
- Mensagens de erro devem explicar o que precisa ser corrigido.

### Tabelas
- Cabeçalhos devem ter hierarquia visual clara.
- Linhas podem realçar suavemente durante a navegação com ponteiro.
- Em telas estreitas, a tabela deve permitir rolagem horizontal sem quebrar o layout.

### Animações
- Entradas devem ser breves e não bloquear a interação.
- Hover e pressionamento devem fornecer retorno visual imediato.
- Nenhum dado ou ação deve depender exclusivamente de movimento.
- A configuração `prefers-reduced-motion` deve ser respeitada.

## Revisão antes de publicar uma tela

1. Verificar hierarquia de título, descrição e ação principal.
2. Conferir estados vazio, carregando, erro e sucesso.
3. Testar navegação por teclado e foco visível.
4. Conferir largura móvel e rolagem de tabelas.
5. Verificar contraste e legibilidade dos textos.
6. Confirmar que as animações não atrapalham usuários que reduziram movimento.
7. Validar o comportamento real dos botões e formulários; aparência não substitui integração funcional.

## Escopo desta camada

As regras complementares deste guia estão em `frontend/src/styles/global.css`. Elas refinam componentes já existentes e não representam, por si só, a implementação de novos módulos de negócio.
