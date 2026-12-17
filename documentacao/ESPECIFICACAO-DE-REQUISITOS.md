# especificação técnica de requisitos do cs-erp

## 1. objetivo e convenções

este documento estrutura os requisitos para análise, implementação, verificação e rastreabilidade. requisitos representam capacidades esperadas; sua documentação não comprova implementação. cada item deve possuir identificador estável, descrição verificável, prioridade, origem, dependências, critérios de aceite e evidência de teste. classifique o estado como implementado, parcial, planejado, bloqueado ou não avaliado.

## 2. atores de referência

| ator | responsabilidade | limite |
|---|---|---|
| administrador da plataforma | configuração técnica global | operações globais necessárias |
| administrador empresarial | gestão de usuários e unidades | empresa autorizada |
| gestor de domínio | acompanhamento e aprovação | módulos e alçadas atribuídos |
| operador | execução de rotinas | ações concedidas |
| consulta/auditoria | leitura e verificação | dados autorizados |
| integração técnica | comunicação máquina a máquina | escopos delimitados |

os perfis são conceituais e precisam ser validados com regras organizacionais.

## 3. requisitos funcionais

### plataforma e identidade
- rf-plt-001: autenticar usuários por credenciais válidas.
- rf-plt-002: associar usuários a contexto empresarial verificável.
- rf-plt-003: consultar dados da empresa corrente conforme autorização.
- rf-plt-004: administrar filiais dentro do escopo empresarial.
- rf-plt-005: gerir usuários e papéis de forma controlada.
- rf-plt-006: registrar eventos relevantes de autenticação e administração.
- rf-plt-007: impedir que parâmetros do cliente ampliem o escopo de acesso.
- rf-plt-008: desativar identidades sem eliminar indevidamente histórico.

### cadastros
- rf-cad-001: manter clientes com identificadores e atributos validados.
- rf-cad-002: manter fornecedores e dados de relacionamento.
- rf-cad-003: manter produtos com unidade de medida e atributos comerciais.
- rf-cad-004: manter depósitos vinculados à organização.
- rf-cad-005: aplicar unicidade no escopo correto.
- rf-cad-006: impedir exclusão indevida de cadastros referenciados.

### estoque
- rf-est-001: registrar entradas, saídas e ajustes autorizados.
- rf-est-002: consultar saldo por produto e depósito.
- rf-est-003: impedir saída superior ao saldo disponível.
- rf-est-004: preservar histórico de movimentos.
- rf-est-005: validar produto, depósito, quantidade e empresa.
- rf-est-006: corrigir operações por movimento compensatório.
- rf-est-007: proteger invariantes contra requisições concorrentes.

### compras
- rf-cmp-001: registrar solicitações de aquisição.
- rf-cmp-002: associar cotações a fornecedores habilitados.
- rf-cmp-003: comparar propostas por critérios documentados.
- rf-cmp-004: controlar aprovação conforme alçada.
- rf-cmp-005: registrar pedido e recebimento.
- rf-cmp-006: integrar recebimento ao estoque sem duplicidade.
- rf-cmp-007: permitir devolução referenciada à operação de origem.

### vendas
- rf-ven-001: registrar propostas e pedidos.
- rf-ven-002: validar cliente e itens do pedido.
- rf-ven-003: verificar disponibilidade antes de reservar estoque.
- rf-ven-004: controlar estados e transições válidas.
- rf-ven-005: integrar faturamento ao financeiro mediante política.
- rf-ven-006: registrar cancelamentos e devoluções com rastreabilidade.

### financeiro
- rf-fin-001: registrar obrigações a pagar e receber.
- rf-fin-002: controlar vencimento, valor, situação e origem.
- rf-fin-003: registrar liquidação parcial ou integral.
- rf-fin-004: impedir duplicidade de baixa.
- rf-fin-005: preservar estornos e ajustes auditáveis.
- rf-fin-006: consultar por período, situação e centro de custo autorizado.

### logística e relatórios
- rf-log-001: organizar remessas e expedições.
- rf-log-002: associar remessas a pedidos e itens de origem.
- rf-log-003: registrar eventos de transporte e entrega.
- rf-log-004: preservar evidências e ocorrências.
- rf-log-005: impedir transições incompatíveis.
- rf-rel-001: oferecer consultas filtráveis e paginadas.
- rf-rel-002: apresentar período, unidade e critérios de cálculo.
- rf-rel-003: respeitar autorização e isolamento empresarial.
- rf-rel-004: limitar exportações e registrar operações sensíveis.

## 4. requisitos não funcionais

### segurança
- rnf-seg-001: autenticar no servidor todo acesso privado.
- rnf-seg-002: negar acesso quando a permissão não puder ser comprovada.
- rnf-seg-003: validar escopo empresarial em operações multiempresa.
- rnf-seg-004: proteger segredos fora do controle de versão.
- rnf-seg-005: não registrar credenciais ou tokens em logs.
- rnf-seg-006: tratar falhas sem revelar sql ou detalhes internos.

### integridade
- rnf-dad-001: aplicar restrições referenciais e de unicidade.
- rnf-dad-002: utilizar representação decimal para valores financeiros.
- rnf-dad-003: executar operações compostas em transações.
- rnf-dad-004: versionar mudanças por migrações.
- rnf-dad-005: definir retenção e descarte por categoria de dado.

### desempenho
- rnf-des-001: paginar listagens extensas.
- rnf-des-002: aplicar índices coerentes com filtros.
- rnf-des-003: medir latência em cenários representativos.
- rnf-des-004: evitar consultas n+1.
- rnf-des-005: estabelecer limites de payload e exportação.

metas de latência e volume devem ser estabelecidas por linha de base e cenário de carga, não por números arbitrários.

### manutenibilidade e acessibilidade
- rnf-man-001: separar transporte, aplicação, domínio e infraestrutura.
- rnf-man-002: documentar contratos e decisões relevantes.
- rnf-man-003: automatizar estilo, testes e compilação.
- rnf-man-004: evitar dependências cíclicas.
- rnf-ace-001: permitir navegação por teclado nas jornadas principais.
- rnf-ace-002: associar rótulos e validações aos campos.
- rnf-ace-003: comunicar estados sem depender somente de cor.
- rnf-ace-004: manter hierarquia semântica e contraste adequado.

## 5. regras transversais

1. operações empresariais não podem confiar somente no identificador de empresa recebido do navegador.
2. entidades transacionais devem preservar referência à origem.
3. alterações de saldo devem possuir trilha de movimentos.
4. operações financeiras devem preservar histórico de liquidação e estorno.
5. transições de estado devem ser explícitas e validadas no servidor.
6. registros referenciados não devem ser removidos sem análise de integridade.
7. datas, moedas, unidades e arredondamentos devem ter semântica definida.
8. operações repetidas devem possuir proteção contra duplicidade quando houver risco de reenvio.

## 6. critérios de aceite e rastreabilidade

cada história deve possuir critérios observáveis no formato dado/quando/então, incluindo fluxo principal, validações, autorização, limites empresariais, erros esperados, efeitos persistidos e auditoria.

| requisito | artefato | verificação mínima |
|---|---|---|
| identidade | rotas e serviços | credenciais e expiração |
| isolamento | dependências e consultas | testes cruzados |
| estoque | serviço e movimentos | saldo e concorrência |
| financeiro | serviços e modelos | valor, baixa e estorno |
| api | schemas e rotas | contrato http |
| interface | páginas e serviços | interação e compilação |

a matriz deve ser atualizada com caminhos reais e identificadores de testes conforme cada requisito for implementado.

## 7. gestão de mudanças

mudanças devem registrar motivação, impacto, dependências, risco, compatibilidade e plano de validação. requisitos obsoletos devem ser marcados como substituídos ou descontinuados, com referência ao sucessor.
