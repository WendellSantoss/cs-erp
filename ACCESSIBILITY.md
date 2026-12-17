# política e guia de acessibilidade — cs-erp

## 1. compromisso

o cs-erp busca oferecer uma aplicação que possa ser compreendida e utilizada por pessoas com diferentes capacidades, dispositivos, tecnologias assistivas e formas de interação.

a acessibilidade deve fazer parte do planejamento, design, implementação, testes e manutenção. não deve ser tratada apenas como uma etapa visual ou como uma verificação automática antes da publicação.

este documento define objetivos e critérios de trabalho. sua existência não significa que todas as páginas estejam auditadas ou que o sistema esteja integralmente em conformidade com wcag, emag ou qualquer certificação.

## 2. objetivos

a interface deve procurar:
- permitir navegação sem depender exclusivamente de mouse;
- apresentar estrutura semântica compreensível;
- oferecer nomes e instruções claras para controles;
- manter foco visível e previsível;
- comunicar erros e resultados de forma perceptível;
- evitar que cor, som ou movimento sejam o único meio de transmitir informação;
- permitir ampliação e leitura sem perda desnecessária de conteúdo;
- respeitar preferências de interação e redução de movimento;
- funcionar de forma consistente em diferentes tamanhos de tela;
- reduzir esforço cognitivo em tarefas administrativas frequentes.

## 3. referências e escopo

como referências de projeto e avaliação, considere:
- diretrizes de acessibilidade para conteúdo web (wcag), em sua versão aplicável;
- documentação de acessibilidade do w3c;
- padrões semânticos html;
- orientações de acessibilidade das plataformas e navegadores;
- requisitos legais aplicáveis ao contexto de implantação.

a seleção de critérios deve considerar a tecnologia utilizada, o público e o contexto real de uso. não declare conformidade com um padrão sem realizar avaliação apropriada.

## 4. estrutura semântica

- utilize elementos html conforme sua finalidade.
- organize títulos em hierarquia lógica.
- identifique regiões principais da página.
- prefira botões para ações e links para navegação.
- associe campos a rótulos programáticos.
- agrupe controles relacionados com estruturas semânticas.
- evite elementos interativos aninhados de maneira inválida.
- forneça nomes acessíveis para controles cujo texto visual não seja suficiente.
- utilize atributos aria somente quando necessário e de forma compatível com a semântica nativa.

a estrutura deve permitir que tecnologias assistivas identifiquem a organização e a finalidade dos elementos.

## 5. teclado e foco

toda funcionalidade essencial deve poder ser operada por teclado, sem exigir movimentos precisos de ponteiro.

critérios de revisão:
- a ordem de tabulação acompanha a sequência lógica do conteúdo;
- todos os controles interativos recebem foco quando necessário;
- o indicador de foco é claramente visível;
- não há armadilhas de teclado;
- menus, diálogos e componentes compostos possuem comportamento previsível;
- ao abrir um diálogo, o foco é encaminhado adequadamente;
- ao fechar um diálogo, o foco retorna ao contexto apropriado;
- atalhos não conflitam com recursos do navegador ou tecnologias assistivas;
- ações importantes não dependem exclusivamente de arrastar e soltar.

não remova o contorno de foco sem oferecer alternativa visual equivalente.

## 6. formulários e validação

formulários são parte central de um erp e devem ser especialmente claros.

- todo campo deve possuir rótulo identificável.
- instruções devem aparecer antes ou junto do campo relevante.
- campos obrigatórios devem ser indicados por texto ou recurso acessível, não apenas por cor.
- formatos esperados devem ser explicados.
- erros devem identificar o campo e orientar como corrigir.
- mensagens de validação devem ser associadas programaticamente ao controle.
- o sistema deve preservar valores válidos quando ocorrer erro, sempre que seguro.
- campos com dados sensíveis devem explicar sua finalidade e tratamento.
- confirmações devem ser utilizadas em ações irreversíveis ou de impacto significativo.

evite apresentar somente uma mensagem genérica no topo quando for possível indicar o campo específico que precisa de correção.

## 7. texto, leitura e compreensão

- utilize linguagem direta e frases objetivas.
- explique siglas e termos específicos quando necessário.
- evite instruções que dependam apenas de posição, cor ou aparência.
- mantenha contraste suficiente entre texto e fundo.
- não transforme parágrafos longos em blocos visuais difíceis de percorrer.
- utilize títulos descritivos e listas para organizar procedimentos.
- dê nomes consistentes a ações equivalentes.
- informe consequências de operações importantes antes da confirmação.

a clareza é especialmente importante em operações financeiras, estoque, cadastros e processos que podem alterar dados.

## 8. cores, contraste e informação visual

- não utilize apenas cor para indicar sucesso, erro, alerta ou estado.
- combine cores com texto, ícones identificados ou outros sinais.
- verifique contraste de texto, ícones essenciais, bordas e estados de foco.
- não utilize imagens de texto quando texto real for possível.
- garanta que gráficos tenham título, legenda e alternativa textual adequada.
- não dependa apenas de gráficos para comunicar valores ou tendências.
- diferencie estados de controles de forma perceptível.

a avaliação de contraste deve considerar texto normal, texto ampliado e componentes gráficos relevantes, conforme o critério de referência adotado.

## 9. imagens, ícones e mídia

- imagens informativas devem possuir texto alternativo que comunique sua finalidade.
- imagens decorativas devem ser ignoradas por tecnologias assistivas.
- ícones que executam ações precisam de nome acessível.
- não utilize emojis ou símbolos isolados como único rótulo de uma ação importante.
- vídeos ou áudios futuros devem considerar legendas, transcrições ou alternativas apropriadas.
- conteúdo visual complexo, como gráficos, deve possuir explicação textual ou dados acessíveis.

o texto alternativo não deve repetir informação desnecessária nem inventar detalhes que a imagem não apresenta.

## 10. tabelas, listas e dados empresariais

tabelas devem possuir cabeçalhos identificáveis e relações claras entre linhas e colunas. evite utilizar tabelas apenas para organizar o layout.

em tabelas extensas:
- mantenha títulos e cabeçalhos compreensíveis;
- identifique a finalidade de ações por linha;
- não dependa exclusivamente da posição para explicar o conteúdo;
- permita navegação e leitura em telas menores;
- ofereça alternativa de consulta quando a estrutura tabular for inadequada.

listas, filtros e resultados devem comunicar quantidade, estado e contexto de forma clara. paginação e filtros precisam de rótulos compreensíveis.

## 11. movimento, tempo e notificações

- evite animações que não acrescentem informação.
- respeite preferências de redução de movimento quando aplicável.
- não utilize flashes ou efeitos que possam causar desconforto.
- não imponha limites de tempo sem necessidade operacional.
- quando um tempo limite for inevitável, informe sua existência e consequências.
- mensagens dinâmicas importantes devem ser anunciadas de forma apropriada.
- notificações não devem interromper continuamente tarefas do usuário.

## 12. responsividade e ampliação

a aplicação deve ser revisada em diferentes larguras de tela e níveis de ampliação. conteúdo essencial não deve desaparecer apenas porque a tela é estreita.

verifique:
- leitura sem rolagem horizontal desnecessária;
- controles com tamanho e espaçamento adequados;
- campos e botões que não fiquem sobrepostos;
- navegação móvel consistente;
- conteúdo que continue disponível com ampliação;
- diálogos que possam ser fechados e operados em telas menores;
- tabelas e painéis com alternativas de apresentação.

## 13. componentes reutilizáveis

componentes compartilhados devem oferecer comportamento acessível por padrão. ao criar ou alterar um componente, documente:
- finalidade e contexto de uso;
- nome acessível esperado;
- comportamento de teclado;
- estados de foco, desabilitado, carregamento e erro;
- relação entre rótulos e conteúdo;
- uso de aria, quando necessário;
- limitações conhecidas.

corrigir um componente compartilhado pode beneficiar diversas telas; por isso, mudanças nele devem incluir testes representativos.

## 14. testes e validação

a avaliação deve combinar verificações automatizadas e manuais.

### verificações automatizadas
- análise de estrutura e atributos;
- identificação de campos sem rótulo;
- detecção de problemas comuns de contraste;
- inspeção de nomes acessíveis;
- análise de elementos interativos inválidos.

### verificações manuais
- navegar por teclado do início ao fim;
- observar foco em menus, formulários e diálogos;
- testar ampliação e redimensionamento;
- verificar mensagens de erro e sucesso;
- revisar textos alternativos;
- avaliar leitura de tabelas e gráficos;
- utilizar leitores de tela quando disponíveis;
- validar fluxos completos, não somente componentes isolados.

ferramentas automáticas não detectam todos os problemas e não substituem avaliação com pessoas e tecnologias assistivas.

## 15. checklist para solicitação de integraçãos

antes de concluir uma alteração de interface, considere:

- [ ] elementos semânticos adequados.
- [ ] títulos e regiões organizados.
- [ ] campos com rótulos e instruções.
- [ ] operação por teclado.
- [ ] foco visível e ordem lógica.
- [ ] mensagens de erro associadas aos campos.
- [ ] contraste e estados visuais revisados.
- [ ] informação não transmitida somente por cor.
- [ ] imagens e ícones com alternativas apropriadas.
- [ ] layout utilizável em telas menores.
- [ ] movimento e notificações avaliados.
- [ ] testes automatizados e manuais registrados.

o checklist deve ser aplicado conforme o escopo; itens não aplicáveis podem ser justificados na solicitação de integração.

## 16. como relatar uma barreira

ao identificar um problema de acessibilidade, abra uma issue sem incluir dados pessoais ou informações confidenciais. informe:
1. página ou componente afetado;
2. tarefa que estava tentando realizar;
3. passos para reproduzir;
4. comportamento observado;
5. comportamento esperado;
6. navegador, dispositivo e tecnologia assistiva, se relevantes;
7. impacto na conclusão da tarefa.

se o problema envolver dados sensíveis ou uma vulnerabilidade, utilize o canal privado correspondente.

## 17. priorização de correções

considere prioritárias as barreiras que:
- impedem acesso a funções essenciais;
- bloqueiam autenticação ou envio de formulários;
- impedem operação por teclado;
- ocultam mensagens críticas;
- provocam perda de dados ou ações involuntárias;
- afetam amplamente componentes compartilhados.

a prioridade deve considerar severidade, quantidade de pessoas afetadas, frequência da tarefa e existência de alternativa acessível.

## 18. estado e evolução

este guia representa critérios de desenvolvimento, não um relatório de conformidade. a situação de cada tela deve ser verificada por testes e revisões reais. problemas conhecidos devem ser registrados e acompanhados até sua resolução.

contribuições para ampliar esta política são bem-vindas. consulte [contributing.md](contributing.md) e siga o [código de conduta](code_of_conduct.md).

---

**projeto:** [wendellsantoss/cs-erp](https://github.com/WendellSantoss/cs-erp)  
**documento:** política e guia de acessibilidade  
**idioma:** português
