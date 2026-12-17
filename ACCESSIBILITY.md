# Política e Guia de Acessibilidade — CS-ERP

## 1. Compromisso

O CS-ERP busca oferecer uma aplicação que possa ser compreendida e utilizada por pessoas com diferentes capacidades, dispositivos, tecnologias assistivas e formas de interação.

A acessibilidade deve fazer parte do planejamento, design, implementação, testes e manutenção. Não deve ser tratada apenas como uma etapa visual ou como uma verificação automática antes da publicação.

Este documento define objetivos e critérios de trabalho. Sua existência não significa que todas as páginas estejam auditadas ou que o sistema esteja integralmente em conformidade com WCAG, eMAG ou qualquer certificação.

## 2. Objetivos

A interface deve procurar:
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

## 3. Referências e escopo

Como referências de projeto e avaliação, considere:
- Diretrizes de Acessibilidade para Conteúdo Web (WCAG), em sua versão aplicável;
- documentação de acessibilidade do W3C;
- padrões semânticos HTML;
- orientações de acessibilidade das plataformas e navegadores;
- requisitos legais aplicáveis ao contexto de implantação.

A seleção de critérios deve considerar a tecnologia utilizada, o público e o contexto real de uso. Não declare conformidade com um padrão sem realizar avaliação apropriada.

## 4. Estrutura semântica

- Utilize elementos HTML conforme sua finalidade.
- Organize títulos em hierarquia lógica.
- Identifique regiões principais da página.
- Prefira botões para ações e links para navegação.
- Associe campos a rótulos programáticos.
- Agrupe controles relacionados com estruturas semânticas.
- Evite elementos interativos aninhados de maneira inválida.
- Forneça nomes acessíveis para controles cujo texto visual não seja suficiente.
- Utilize atributos ARIA somente quando necessário e de forma compatível com a semântica nativa.

A estrutura deve permitir que tecnologias assistivas identifiquem a organização e a finalidade dos elementos.

## 5. Teclado e foco

Toda funcionalidade essencial deve poder ser operada por teclado, sem exigir movimentos precisos de ponteiro.

Critérios de revisão:
- a ordem de tabulação acompanha a sequência lógica do conteúdo;
- todos os controles interativos recebem foco quando necessário;
- o indicador de foco é claramente visível;
- não há armadilhas de teclado;
- menus, diálogos e componentes compostos possuem comportamento previsível;
- ao abrir um diálogo, o foco é encaminhado adequadamente;
- ao fechar um diálogo, o foco retorna ao contexto apropriado;
- atalhos não conflitam com recursos do navegador ou tecnologias assistivas;
- ações importantes não dependem exclusivamente de arrastar e soltar.

Não remova o contorno de foco sem oferecer alternativa visual equivalente.

## 6. Formulários e validação

Formulários são parte central de um ERP e devem ser especialmente claros.

- Todo campo deve possuir rótulo identificável.
- Instruções devem aparecer antes ou junto do campo relevante.
- Campos obrigatórios devem ser indicados por texto ou recurso acessível, não apenas por cor.
- Formatos esperados devem ser explicados.
- Erros devem identificar o campo e orientar como corrigir.
- Mensagens de validação devem ser associadas programaticamente ao controle.
- O sistema deve preservar valores válidos quando ocorrer erro, sempre que seguro.
- Campos com dados sensíveis devem explicar sua finalidade e tratamento.
- Confirmações devem ser utilizadas em ações irreversíveis ou de impacto significativo.

Evite apresentar somente uma mensagem genérica no topo quando for possível indicar o campo específico que precisa de correção.

## 7. Texto, leitura e compreensão

- Utilize linguagem direta e frases objetivas.
- Explique siglas e termos específicos quando necessário.
- Evite instruções que dependam apenas de posição, cor ou aparência.
- Mantenha contraste suficiente entre texto e fundo.
- Não transforme parágrafos longos em blocos visuais difíceis de percorrer.
- Utilize títulos descritivos e listas para organizar procedimentos.
- Dê nomes consistentes a ações equivalentes.
- Informe consequências de operações importantes antes da confirmação.

A clareza é especialmente importante em operações financeiras, estoque, cadastros e processos que podem alterar dados.

## 8. Cores, contraste e informação visual

- Não utilize apenas cor para indicar sucesso, erro, alerta ou estado.
- Combine cores com texto, ícones identificados ou outros sinais.
- Verifique contraste de texto, ícones essenciais, bordas e estados de foco.
- Não utilize imagens de texto quando texto real for possível.
- Garanta que gráficos tenham título, legenda e alternativa textual adequada.
- Não dependa apenas de gráficos para comunicar valores ou tendências.
- Diferencie estados de controles de forma perceptível.

A avaliação de contraste deve considerar texto normal, texto ampliado e componentes gráficos relevantes, conforme o critério de referência adotado.

## 9. Imagens, ícones e mídia

- Imagens informativas devem possuir texto alternativo que comunique sua finalidade.
- Imagens decorativas devem ser ignoradas por tecnologias assistivas.
- Ícones que executam ações precisam de nome acessível.
- Não utilize emojis ou símbolos isolados como único rótulo de uma ação importante.
- Vídeos ou áudios futuros devem considerar legendas, transcrições ou alternativas apropriadas.
- Conteúdo visual complexo, como gráficos, deve possuir explicação textual ou dados acessíveis.

O texto alternativo não deve repetir informação desnecessária nem inventar detalhes que a imagem não apresenta.

## 10. Tabelas, listas e dados empresariais

Tabelas devem possuir cabeçalhos identificáveis e relações claras entre linhas e colunas. Evite utilizar tabelas apenas para organizar o layout.

Em tabelas extensas:
- mantenha títulos e cabeçalhos compreensíveis;
- identifique a finalidade de ações por linha;
- não dependa exclusivamente da posição para explicar o conteúdo;
- permita navegação e leitura em telas menores;
- ofereça alternativa de consulta quando a estrutura tabular for inadequada.

Listas, filtros e resultados devem comunicar quantidade, estado e contexto de forma clara. Paginação e filtros precisam de rótulos compreensíveis.

## 11. Movimento, tempo e notificações

- Evite animações que não acrescentem informação.
- Respeite preferências de redução de movimento quando aplicável.
- Não utilize flashes ou efeitos que possam causar desconforto.
- Não imponha limites de tempo sem necessidade operacional.
- Quando um tempo limite for inevitável, informe sua existência e consequências.
- Mensagens dinâmicas importantes devem ser anunciadas de forma apropriada.
- Notificações não devem interromper continuamente tarefas do usuário.

## 12. Responsividade e ampliação

A aplicação deve ser revisada em diferentes larguras de tela e níveis de ampliação. Conteúdo essencial não deve desaparecer apenas porque a tela é estreita.

Verifique:
- leitura sem rolagem horizontal desnecessária;
- controles com tamanho e espaçamento adequados;
- campos e botões que não fiquem sobrepostos;
- navegação móvel consistente;
- conteúdo que continue disponível com ampliação;
- diálogos que possam ser fechados e operados em telas menores;
- tabelas e painéis com alternativas de apresentação.

## 13. Componentes reutilizáveis

Componentes compartilhados devem oferecer comportamento acessível por padrão. Ao criar ou alterar um componente, documente:
- finalidade e contexto de uso;
- nome acessível esperado;
- comportamento de teclado;
- estados de foco, desabilitado, carregamento e erro;
- relação entre rótulos e conteúdo;
- uso de ARIA, quando necessário;
- limitações conhecidas.

Corrigir um componente compartilhado pode beneficiar diversas telas; por isso, mudanças nele devem incluir testes representativos.

## 14. Testes e validação

A avaliação deve combinar verificações automatizadas e manuais.

### Verificações automatizadas
- análise de estrutura e atributos;
- identificação de campos sem rótulo;
- detecção de problemas comuns de contraste;
- inspeção de nomes acessíveis;
- análise de elementos interativos inválidos.

### Verificações manuais
- navegar por teclado do início ao fim;
- observar foco em menus, formulários e diálogos;
- testar ampliação e redimensionamento;
- verificar mensagens de erro e sucesso;
- revisar textos alternativos;
- avaliar leitura de tabelas e gráficos;
- utilizar leitores de tela quando disponíveis;
- validar fluxos completos, não somente componentes isolados.

Ferramentas automáticas não detectam todos os problemas e não substituem avaliação com pessoas e tecnologias assistivas.

## 15. Checklist para solicitação de integraçãos

Antes de concluir uma alteração de interface, considere:

- [ ] Elementos semânticos adequados.
- [ ] Títulos e regiões organizados.
- [ ] Campos com rótulos e instruções.
- [ ] Operação por teclado.
- [ ] Foco visível e ordem lógica.
- [ ] Mensagens de erro associadas aos campos.
- [ ] Contraste e estados visuais revisados.
- [ ] Informação não transmitida somente por cor.
- [ ] Imagens e ícones com alternativas apropriadas.
- [ ] Layout utilizável em telas menores.
- [ ] Movimento e notificações avaliados.
- [ ] Testes automatizados e manuais registrados.

O checklist deve ser aplicado conforme o escopo; itens não aplicáveis podem ser justificados na solicitação de integração.

## 16. Como relatar uma barreira

Ao identificar um problema de acessibilidade, abra uma issue sem incluir dados pessoais ou informações confidenciais. Informe:
1. página ou componente afetado;
2. tarefa que estava tentando realizar;
3. passos para reproduzir;
4. comportamento observado;
5. comportamento esperado;
6. navegador, dispositivo e tecnologia assistiva, se relevantes;
7. impacto na conclusão da tarefa.

Se o problema envolver dados sensíveis ou uma vulnerabilidade, utilize o canal privado correspondente.

## 17. Priorização de correções

Considere prioritárias as barreiras que:
- impedem acesso a funções essenciais;
- bloqueiam autenticação ou envio de formulários;
- impedem operação por teclado;
- ocultam mensagens críticas;
- provocam perda de dados ou ações involuntárias;
- afetam amplamente componentes compartilhados.

A prioridade deve considerar severidade, quantidade de pessoas afetadas, frequência da tarefa e existência de alternativa acessível.

## 18. Estado e evolução

Este guia representa critérios de desenvolvimento, não um relatório de conformidade. A situação de cada tela deve ser verificada por testes e revisões reais. Problemas conhecidos devem ser registrados e acompanhados até sua resolução.

Contribuições para ampliar esta política são bem-vindas. Consulte [CONTRIBUTING.md](CONTRIBUTING.md) e siga o [Código de Conduta](CODE_OF_CONDUCT.md).

---

**Projeto:** [WendellSantoss/cs-erp](https://github.com/WendellSantoss/cs-erp)  
**Documento:** Política e Guia de Acessibilidade  
**Idioma:** Português
