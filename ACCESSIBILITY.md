# Política e guia de acessibilidade — cs-erp

## 1. Compromisso e abrangência

O cs-erp busca oferecer uma aplicação que possa ser compreendida e utilizada por pessoas com diferentes capacidades, dispositivos, tecnologias assistivas e formas de interação.

A acessibilidade deve fazer parte do planejamento, design, implementação, testes e manutenção. Não deve ser tratada apenas como uma etapa visual ou como uma verificação automática antes da publicação.

Este documento define objetivos e critérios de trabalho. Sua existência não significa que todas as páginas tenham sido auditadas nem que o sistema esteja integralmente em conformidade com wcag, emag ou qualquer certificação.

## 2. Objetivos de acessibilidade

A interface deve procurar:

- Permitir navegação sem depender exclusivamente de mouse;
- Apresentar estrutura semântica compreensível;
- Oferecer nomes e instruções claras para controles;
- Manter foco visível e previsível;
- Comunicar erros e resultados de forma perceptível;
- Não utilizar cor, som ou movimento como único meio de transmitir informação;
- Permitir ampliação e leitura sem perda desnecessária de conteúdo;
- Respeitar preferências de interação e redução de movimento;
- Funcionar de forma consistente em diferentes tamanhos de tela;
- Reduzir esforço cognitivo em tarefas administrativas frequentes.

## 3. Referências e critérios

Como referências para projeto e avaliação, considere:

- Diretrizes de acessibilidade para conteúdo web (wcag), na versão aplicável;
- Documentação de acessibilidade do w3c;
- Padrões semânticos do html;
- Orientações de acessibilidade das plataformas e dos navegadores;
- Requisitos legais aplicáveis ao contexto de implantação.

A seleção de critérios deve considerar tecnologia, público e contexto real de uso. Não declare conformidade com um padrão sem realizar avaliação apropriada e documentada.

## 4. Estrutura semântica

- Utilize elementos html conforme sua finalidade;
- Organize títulos em hierarquia lógica;
- Identifique as regiões principais da página;
- Prefira botões para ações e links para navegação;
- Associe campos a rótulos programáticos;
- Agrupe controles relacionados com estruturas semânticas;
- Evite elementos interativos aninhados de maneira inválida;
- Forneça nomes acessíveis para controles cujo texto visual seja insuficiente;
- Utilize atributos aria somente quando necessário e de forma compatível com a semântica nativa.

A estrutura deve permitir que tecnologias assistivas identifiquem a organização e a finalidade dos elementos.

## 5. Teclado e foco

Toda funcionalidade essencial deve poder ser operada por teclado, sem exigir movimentos precisos de ponteiro.

Critérios de revisão:

- A ordem de tabulação acompanha a sequência lógica do conteúdo;
- Controles interativos recebem foco de maneira previsível;
- O indicador de foco é claramente visível;
- Não existem armadilhas de teclado;
- Menus, diálogos e componentes compostos possuem comportamento previsível;
- Ao abrir um diálogo, o foco é encaminhado adequadamente;
- Ao fechar um diálogo, o foco retorna ao contexto apropriado;
- Atalhos não conflitam com recursos do navegador ou tecnologias assistivas;
- Ações importantes não dependem exclusivamente de arrastar e soltar.

Não remova o contorno de foco sem oferecer alternativa visual equivalente.

## 6. Formulários e validação

Formulários são parte central de um sistema de gestão e devem ser especialmente claros.

- Todo campo deve possuir rótulo identificável;
- Instruções devem aparecer antes ou junto do campo relevante;
- Campos obrigatórios devem ser indicados por texto ou recurso acessível, não apenas por cor;
- Formatos esperados devem ser explicados;
- Erros devem identificar o campo e orientar como corrigi-lo;
- Mensagens de validação devem ser associadas programaticamente ao controle;
- Valores válidos devem ser preservados após erros, sempre que seguro;
- Campos com dados sensíveis devem explicar sua finalidade e tratamento;
- Confirmações devem ser utilizadas em ações irreversíveis ou de impacto significativo.

Evite apresentar somente uma mensagem genérica no topo quando for possível indicar o campo específico que precisa de correção.

## 7. Texto, leitura e compreensão

- Utilize linguagem direta e frases objetivas;
- Explique siglas e termos específicos quando necessário;
- Evite instruções que dependam apenas de posição, cor ou aparência;
- Mantenha contraste suficiente entre texto e fundo;
- Divida conteúdos extensos em seções compreensíveis;
- Utilize títulos descritivos e listas para organizar procedimentos;
- Dê nomes consistentes a ações equivalentes;
- Informe as consequências de operações importantes antes da confirmação.

A clareza é especialmente importante em operações financeiras, estoque, cadastros e processos que podem alterar dados.

## 8. Cores, contraste e informação visual

- Não utilize apenas cor para indicar sucesso, erro, alerta ou estado;
- Combine cores com texto, ícones identificados ou outros sinais;
- Verifique o contraste de textos, ícones essenciais, bordas e estados de foco;
- Não utilize imagens de texto quando texto real for possível;
- Garanta que gráficos tenham título, legenda e alternativa textual adequada;
- Não dependa exclusivamente de gráficos para comunicar valores ou tendências;
- Diferencie estados de controles de forma perceptível.

A avaliação de contraste deve considerar texto normal, texto ampliado e componentes gráficos relevantes, conforme o critério de referência adotado.

## 9. Imagens, ícones e mídia

- Imagens informativas devem possuir texto alternativo que comunique sua finalidade;
- Imagens decorativas devem ser ignoradas por tecnologias assistivas;
- Ícones que executam ações precisam de nome acessível;
- Não utilize símbolos isolados como único rótulo de uma ação importante;
- Vídeos e áudios devem considerar legendas, transcrições ou alternativas apropriadas;
- Conteúdo visual complexo, como gráficos, deve possuir explicação textual ou dados acessíveis.

O texto alternativo não deve repetir informação desnecessária nem inventar detalhes que a imagem não apresenta.

## 10. Tabelas, listas e dados empresariais

Tabelas devem possuir cabeçalhos identificáveis e relações claras entre linhas e colunas. Não utilize tabelas apenas para organizar o layout.

Em tabelas extensas:

- Mantenha títulos e cabeçalhos compreensíveis;
- Identifique a finalidade das ações por linha;
- Não dependa exclusivamente da posição para explicar o conteúdo;
- Permita navegação e leitura em telas menores;
- Ofereça alternativa de consulta quando a estrutura tabular for inadequada.

Listas, filtros e resultados devem comunicar quantidade, estado e contexto. Paginação e filtros precisam de rótulos compreensíveis.

## 11. Movimento, tempo e notificações

- Evite animações que não acrescentem informação;
- Respeite preferências de redução de movimento quando aplicável;
- Não utilize flashes ou efeitos que possam causar desconforto;
- Não imponha limites de tempo sem necessidade operacional;
- Quando um limite for inevitável, informe sua existência e suas consequências;
- Mensagens dinâmicas importantes devem ser anunciadas de forma apropriada;
- Notificações não devem interromper continuamente as tarefas.

## 12. Responsividade e ampliação

A aplicação deve ser revisada em diferentes larguras de tela e níveis de ampliação. Conteúdo essencial não deve desaparecer apenas porque a tela é estreita.

Verifique:

- Leitura sem rolagem horizontal desnecessária;
- Controles com tamanho e espaçamento adequados;
- Campos e botões sem sobreposição;
- Navegação móvel consistente;
- Conteúdo disponível após ampliação;
- Diálogos operáveis em telas menores;
- Tabelas e painéis com alternativas de apresentação.

## 13. Componentes reutilizáveis

Componentes compartilhados devem oferecer comportamento acessível por padrão. Ao criar ou alterar um componente, documente:

- Finalidade e contexto de uso;
- Nome acessível esperado;
- Comportamento de teclado;
- Estados de foco, desabilitado, carregamento e erro;
- Relação entre rótulos e conteúdo;
- Uso de aria, quando necessário;
- Limitações conhecidas.

Mudanças em componentes compartilhados devem incluir testes representativos, pois podem afetar diversas telas.

## 14. Testes e validação

A avaliação deve combinar verificações automatizadas e manuais.

### Verificações automatizadas

- Análise de estrutura e atributos;
- Identificação de campos sem rótulo;
- Detecção de problemas comuns de contraste;
- Inspeção de nomes acessíveis;
- Análise de elementos interativos inválidos.

### Verificações manuais

- Navegar por teclado do início ao fim;
- Observar o foco em menus, formulários e diálogos;
- Testar ampliação e redimensionamento;
- Verificar mensagens de erro e sucesso;
- Revisar textos alternativos;
- Avaliar leitura de tabelas e gráficos;
- Utilizar leitores de tela quando disponíveis;
- Validar fluxos completos, não somente componentes isolados.

Ferramentas automáticas não detectam todos os problemas e não substituem avaliações com pessoas e tecnologias assistivas.

## 15. Checklist para pull requests

Antes de concluir uma alteração de interface, considere:

- [ ] elementos semânticos adequados;
- [ ] títulos e regiões organizados;
- [ ] campos com rótulos e instruções;
- [ ] operação por teclado;
- [ ] foco visível e ordem lógica;
- [ ] mensagens de erro associadas aos campos;
- [ ] contraste e estados visuais revisados;
- [ ] informação não transmitida somente por cor;
- [ ] imagens e ícones com alternativas apropriadas;
- [ ] layout utilizável em telas menores;
- [ ] movimento e notificações avaliados;
- [ ] testes automatizados e manuais registrados.

Aplique o checklist conforme o escopo. Itens não aplicáveis podem ser justificados na descrição da pull request.

## 16. Como relatar uma barreira

Ao identificar um problema de acessibilidade, abra uma issue sem incluir dados pessoais ou informações confidenciais. Informe:

1. Página ou componente afetado;
2. Tarefa que estava tentando realizar;
3. Passos para reproduzir;
4. Comportamento observado;
5. Comportamento esperado;
6. Navegador, dispositivo e tecnologia assistiva, se relevantes;
7. Impacto na conclusão da tarefa.

Se o problema envolver dados sensíveis ou uma vulnerabilidade, utilize o canal privado correspondente.

## 17. Priorização de correções

Considere prioritárias as barreiras que:

- Impedem acesso a funções essenciais;
- Bloqueiam autenticação ou envio de formulários;
- Impedem operação por teclado;
- Ocultam mensagens críticas;
- Provocam perda de dados ou ações involuntárias;
- Afetam amplamente componentes compartilhados.

A prioridade deve considerar severidade, quantidade de pessoas afetadas, frequência da tarefa e existência de alternativa acessível.

## 18. Estado e evolução

Este guia representa critérios de desenvolvimento, não um relatório de conformidade. A situação de cada tela deve ser verificada por testes e revisões reais. Problemas conhecidos devem ser registrados e acompanhados até sua resolução.

Contribuições para ampliar esta política são bem-vindas. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e siga o [código de conduta](CODE_OF_CONDUCT.md).

---
**projeto:** [wendellsantoss/cs-erp](https://github.com/WendellSantoss/cs-erp)  
**documento:** política e guia de acessibilidade  
**idioma:** português