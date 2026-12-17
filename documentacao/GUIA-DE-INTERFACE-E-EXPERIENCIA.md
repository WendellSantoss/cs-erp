# guia de interface e experiência do cs-erp

este documento registra as diretrizes visuais aplicadas à interface web do cs-erp. o objetivo é manter uma experiência consistente entre os módulos, sem transformar animações e efeitos em obstáculos para o trabalho diário.

## princípios

- **clareza operacional:** títulos, ações principais e estados devem ser fáceis de localizar.
- **consistência:** botões, campos, cartões, tabelas e indicadores devem manter padrões compartilhados.
- **feedback:** interações devem apresentar estados visuais de foco, seleção, hover, carregamento e indisponibilidade.
- **responsividade:** os painéis devem continuar utilizáveis em telas menores, com tabelas roláveis e navegação adaptável.
- **acessibilidade:** foco de teclado visível, contraste adequado e respeito à preferência de redução de movimento do sistema operacional.
- **discrição:** transições curtas ajudam a orientar; animações contínuas e efeitos excessivos devem ser evitados.

## identidade visual

a interface utiliza uma base neutra para leitura prolongada, azul para ações e estados de seleção, superfícies claras para conteúdo e uma navegação escura para separar a área de trabalho. bordas suaves, sombras discretas e cantos consistentes ajudam a estabelecer hierarquia sem competir com os dados.

## componentes e padrões

### navegação
- a navegação lateral diferencia claramente o item ativo.
- o menu móvel deve permitir abertura e fechamento sem ocultar o conteúdo de forma permanente.
- o cabeçalho permanece visível durante a rolagem para preservar o contexto da tela.

### cartões e indicadores
- indicadores resumem informações; não substituem relatórios detalhados.
- cartões podem apresentar elevação discreta ao passar o ponteiro.
- conteúdo importante deve permanecer legível sem depender de cor ou animação.

### formulários
- rótulos devem permanecer visíveis.
- campos em foco recebem realce e contorno perceptível.
- ações de confirmação e cancelamento devem ser visualmente distintas.
- mensagens de erro devem explicar o que precisa ser corrigido.

### tabelas
- cabeçalhos devem ter hierarquia visual clara.
- linhas podem realçar suavemente durante a navegação com ponteiro.
- em telas estreitas, a tabela deve permitir rolagem horizontal sem quebrar o layout.

### animações
- entradas devem ser breves e não bloquear a interação.
- hover e pressionamento devem fornecer retorno visual imediato.
- nenhum dado ou ação deve depender exclusivamente de movimento.
- a configuração `prefers-reduced-motion` deve ser respeitada.

## revisão antes de publicar uma tela

1. verificar hierarquia de título, descrição e ação principal.
2. conferir estados vazio, carregando, erro e sucesso.
3. testar navegação por teclado e foco visível.
4. conferir largura móvel e rolagem de tabelas.
5. verificar contraste e legibilidade dos textos.
6. confirmar que as animações não atrapalham usuários que reduziram movimento.
7. validar o comportamento real dos botões e formulários; aparência não substitui integração funcional.

## escopo desta camada

as regras complementares deste guia estão em `frontend/src/styles/global.css`. elas refinam componentes já existentes e não representam, por si só, a implementação de novos módulos de negócio.
