
## Visão funcional detalhada

O CS-ERP está sendo organizado para apoiar rotinas administrativas e operacionais de empresas. A proposta é reunir informações que normalmente ficam distribuídas entre planilhas, sistemas isolados e processos manuais. A centralização deve reduzir retrabalho e facilitar a consulta, mas depende de regras consistentes, cadastros confiáveis e controle de acesso adequado.

### Ciclo operacional de referência

O fluxo abaixo representa uma visão de negócio pretendida. Nem todas as etapas possuem implementação no código atual.

1. **Configuração da empresa:** registrar dados organizacionais, filiais, usuários e parâmetros.
2. **Cadastros básicos:** manter clientes, fornecedores, produtos, serviços e unidades.
3. **Planejamento:** organizar solicitações, compras, vendas e atividades operacionais.
4. **Execução:** registrar recebimentos, movimentações, entregas e demais eventos.
5. **Controle:** acompanhar saldos, pendências, vencimentos e ocorrências.
6. **Análise:** consultar relatórios e indicadores conforme as permissões do usuário.
7. **Auditoria:** preservar evidências suficientes para explicar alterações e operações relevantes.

### Regras transversais esperadas

- Cada registro empresarial deve possuir vínculo claro com seu contexto organizacional.
- Operações que alteram saldos ou valores devem ser transacionais e possuir validações no servidor.
- Exclusões de registros utilizados por outras operações devem considerar integridade referencial e histórico.
- Datas, valores monetários, quantidades e unidades devem ter formatos e regras explícitas.
- Listagens extensas devem prever paginação, filtros e limites de consulta.
- Mensagens de erro devem orientar a correção sem revelar detalhes internos ou segredos.
- A interface deve refletir permissões, mas a autorização definitiva sempre pertence à API.

## Domínios e limites de responsabilidade

A organização modular procura manter responsabilidades claras. A divisão abaixo serve como referência para a evolução; não significa que todos os domínios estejam implementados.

| Domínio | Responsabilidade prevista | Exemplos de entidades |
|---|---|---|
| Plataforma | Identidade, empresas e parâmetros | Usuário, empresa, filial, papel |
| Cadastros | Dados mestres compartilhados | Cliente, fornecedor, produto |
| Estoque | Quantidades e localização física | Depósito, saldo, movimento |
| Compras | Aquisição e recebimento | Solicitação, cotação, pedido |
| Vendas | Comercialização e atendimento | Oportunidade, pedido, item |
| Financeiro | Obrigações e movimentação financeira | Conta, título, pagamento |
| Logística | Separação, expedição e transporte | Remessa, rota, entrega |
| Pessoas | Informações administrativas de equipe | Colaborador, departamento |
| Relatórios | Consultas e indicadores | Consulta, relatório, métrica |
| Integrações | Comunicação com serviços externos | Conector, evento, credencial |

### Integração entre módulos

A comunicação entre domínios deve ocorrer por contratos explícitos. Um módulo não deve alterar diretamente estruturas internas de outro módulo sem passar por uma interface de aplicação definida. Quando uma operação envolver mais de um domínio, sua consistência deve ser documentada e testada.

Antes de introduzir processamento assíncrono, filas ou eventos distribuídos, avalie se uma transação local e uma chamada direta são suficientes. A complexidade adicional deve resolver uma necessidade comprovada, como desacoplamento, volume ou tolerância a falhas.

## Padrões de experiência da aplicação

A interface deve manter consistência entre telas e reduzir ambiguidades operacionais.

- Utilize títulos que identifiquem claramente a entidade ou tarefa atual.
- Mantenha ações principais em posições previsíveis.
- Diferencie ações de consulta, criação, edição e cancelamento.
- Solicite confirmação para operações destrutivas ou de impacto relevante.
- Mostre estados de carregamento, sucesso, vazio e erro.
- Preserve filtros e contexto de navegação quando isso facilitar o trabalho.
- Evite formulários excessivamente longos; agrupe campos por assunto.
- Informe quais campos são obrigatórios e explique validações específicas.
- Apresente datas, moedas e números de acordo com a localidade configurada.
- Não dependa exclusivamente de cor, ícone ou posição para comunicar significado.

## Modelo de qualidade

A qualidade deve ser verificada continuamente, não apenas antes de uma publicação.

| Dimensão | Pergunta de revisão | Evidência recomendada |
|---|---|---|
| Correção | A regra produz o resultado esperado? | Testes unitários e de integração |
| Segurança | Usuários não autorizados são bloqueados? | Testes positivos e negativos |
| Integridade | Operações preservam consistência? | Testes transacionais e de banco |
| Usabilidade | A tarefa pode ser concluída com clareza? | Revisão de fluxo e feedback |
| Acessibilidade | Controles são utilizáveis por diferentes pessoas? | Testes manuais e automatizados |
| Desempenho | Consultas e telas respondem adequadamente? | Medições em cenário representativo |
| Manutenibilidade | A mudança é compreensível e isolada? | Revisão de código e documentação |
| Operabilidade | É possível diagnosticar falhas? | Logs, métricas e procedimentos |

## Estratégia de testes por camada

- **Unidade:** regras de domínio, validadores, funções auxiliares e transformações.
- **Integração:** serviços com banco, autenticação, autorização e limites entre módulos.
- **API:** contratos, códigos HTTP, validação de payloads e respostas de erro.
- **Interface:** componentes, formulários, navegação e estados de tela.
- **Ponta a ponta:** jornadas críticas completas, quando houver ambiente estável.
- **Regressão:** cenários que já apresentaram defeitos ou risco de recorrência.
- **Segurança:** acesso indevido, isolamento empresarial, entrada inválida e exposição de dados.

Testes devem utilizar dados sintéticos e ambientes isolados. Não execute testes destrutivos contra bancos compartilhados ou ambientes de terceiros.

## Convenções de dados e auditoria

Ao criar ou alterar entidades, documente:

1. Identificador e estratégia de geração.
2. Campos obrigatórios, opcionais e valores padrão.
3. Relacionamentos e regras de exclusão.
4. Escopo de empresa e filial.
5. Campos de criação e atualização, quando aplicáveis.
6. Regras de unicidade e índices.
7. Estados permitidos e transições válidas.
8. Requisitos de auditoria e retenção.
9. Comportamento em concorrência.
10. Estratégia de migração e compatibilidade.

A auditoria deve registrar eventos relevantes sem armazenar senhas, tokens, segredos ou conteúdo pessoal desnecessário. O acesso aos registros de auditoria também precisa ser controlado.

## Configuração por ambiente

Mantenha configurações separadas para desenvolvimento, testes e produção. O arquivo `.env.example` deve conter apenas nomes e valores demonstrativos. Arquivos com credenciais reais não devem ser versionados.

Antes de disponibilizar um ambiente:
- confira variáveis obrigatórias e seus valores;
- valide conectividade com dependências;
- restrinja origens CORS;
- configure HTTPS no ambiente publicado;
- confirme permissões mínimas do banco;
- teste backup e restauração;
- verifique logs e tratamento de exceções;
- remova dados e contas de demonstração.

## Como navegar pelo repositório

| Necessidade | Local recomendado |
|---|---|
| Entender a API | `backend/app/api/` |
| Consultar regras e módulos | `backend/app/modules/` |
| Ver configurações centrais | `backend/app/core/` |
| Consultar persistência | `backend/app/db/` e migrações |
| Trabalhar na interface | `frontend/src/` |
| Consultar testes | `backend/tests/` e testes do frontend |
| Entender banco e consultas | `banco-de-dados/` |
| Consultar decisões e guias | `documentacao/` |
| Preparar ambiente | `implantacao/` |
| Colaborar | `.github/`, `CONTRIBUTING.md` e `COMO-CONTRIBUIR.md` |

Os diretórios podem conter guias de organização e áreas ainda em planejamento. Verifique os arquivos de implementação e os testes antes de assumir que um recurso está disponível.

## Critérios para considerar um módulo concluído

Um módulo não deve ser marcado como concluído apenas porque possui diretório, tela ou endpoint. A entrega precisa apresentar, conforme o escopo:

- requisitos e regras de negócio documentados;
- modelos e migrações revisados;
- validação de entrada e respostas consistentes;
- autenticação e autorização aplicadas no servidor;
- isolamento empresarial e integridade referencial;
- testes unitários e de integração relevantes;
- interface conectada à API, quando aplicável;
- tratamento de carregamento, erro e ausência de dados;
- documentação de configuração e operação;
- revisão de segurança e acessibilidade;
- evidência de execução das verificações.

## Como propor uma evolução

Ao sugerir uma funcionalidade, descreva o problema que ela resolve, quem será afetado, o fluxo esperado, as regras, os dados envolvidos e os critérios de aceite. Divida entregas grandes em etapas pequenas e verificáveis. Acompanhe o trabalho pelas [issues](https://github.com/WendellSantoss/cs-erp/issues) e pelo [roadmap](ROADMAP.md).

## Perguntas frequentes

**O CS-ERP está pronto para uso empresarial em produção?**  
Não. O projeto está em desenvolvimento ativo, possui cobertura parcial e ainda exige validações técnicas, operacionais e de segurança.

**Toda pasta representa uma funcionalidade disponível?**  
Não. Algumas pastas documentam a arquitetura pretendida ou reservam espaço para módulos futuros.

**Posso contribuir mesmo sem conhecer toda a arquitetura?**  
Sim. Comece por uma issue delimitada, consulte os guias e peça esclarecimentos antes de alterar componentes compartilhados.

**Onde devo relatar uma vulnerabilidade?**  
Utilize o canal privado indicado em [SECURITY.md](SECURITY.md), nunca uma issue pública com detalhes exploráveis.

**Como sei se uma alteração foi validada?**  
Consulte a pull request, os logs das verificações e os testes executados. Não considere uma alteração validada apenas por ter sido integrada.

## Documentos e políticas relacionados

- [Código de Conduta](CODE_OF_CONDUCT.md)
- [Como contribuir](CONTRIBUTING.md)
- [Política de Segurança](SECURITY.md)
- [Acessibilidade](ACCESSIBILITY.md)
- [Arquitetura](ARCHITECTURE.md)
- [Plano de evolução](ROADMAP.md)
- [Suporte](SUPPORT.md)
