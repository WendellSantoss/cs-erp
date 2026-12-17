# Especificação Técnica de Requisitos do CS-ERP

## 1. Objetivo e convenções

Este documento estrutura os requisitos para análise, implementação, verificação e rastreabilidade. Requisitos representam capacidades esperadas; sua documentação não comprova implementação. Cada item deve possuir identificador estável, descrição verificável, prioridade, origem, dependências, critérios de aceite e evidência de teste. Classifique o estado como implementado, parcial, planejado, bloqueado ou não avaliado.

## 2. Atores de referência

| Ator | Responsabilidade | Limite |
|---|---|---|
| Administrador da plataforma | Configuração técnica global | Operações globais necessárias |
| Administrador empresarial | Gestão de usuários e unidades | Empresa autorizada |
| Gestor de domínio | Acompanhamento e aprovação | Módulos e alçadas atribuídos |
| Operador | Execução de rotinas | Ações concedidas |
| Consulta/Auditoria | Leitura e verificação | Dados autorizados |
| Integração técnica | Comunicação máquina a máquina | Escopos delimitados |

Os perfis são conceituais e precisam ser validados com regras organizacionais.

## 3. Requisitos funcionais

### Plataforma e identidade
- RF-PLT-001: autenticar usuários por credenciais válidas.
- RF-PLT-002: associar usuários a contexto empresarial verificável.
- RF-PLT-003: consultar dados da empresa corrente conforme autorização.
- RF-PLT-004: administrar filiais dentro do escopo empresarial.
- RF-PLT-005: gerir usuários e papéis de forma controlada.
- RF-PLT-006: registrar eventos relevantes de autenticação e administração.
- RF-PLT-007: impedir que parâmetros do cliente ampliem o escopo de acesso.
- RF-PLT-008: desativar identidades sem eliminar indevidamente histórico.

### Cadastros
- RF-CAD-001: manter clientes com identificadores e atributos validados.
- RF-CAD-002: manter fornecedores e dados de relacionamento.
- RF-CAD-003: manter produtos com unidade de medida e atributos comerciais.
- RF-CAD-004: manter depósitos vinculados à organização.
- RF-CAD-005: aplicar unicidade no escopo correto.
- RF-CAD-006: impedir exclusão indevida de cadastros referenciados.

### Estoque
- RF-EST-001: registrar entradas, saídas e ajustes autorizados.
- RF-EST-002: consultar saldo por produto e depósito.
- RF-EST-003: impedir saída superior ao saldo disponível.
- RF-EST-004: preservar histórico de movimentos.
- RF-EST-005: validar produto, depósito, quantidade e empresa.
- RF-EST-006: corrigir operações por movimento compensatório.
- RF-EST-007: proteger invariantes contra requisições concorrentes.

### Compras
- RF-CMP-001: registrar solicitações de aquisição.
- RF-CMP-002: associar cotações a fornecedores habilitados.
- RF-CMP-003: comparar propostas por critérios documentados.
- RF-CMP-004: controlar aprovação conforme alçada.
- RF-CMP-005: registrar pedido e recebimento.
- RF-CMP-006: integrar recebimento ao estoque sem duplicidade.
- RF-CMP-007: permitir devolução referenciada à operação de origem.

### Vendas
- RF-VEN-001: registrar propostas e pedidos.
- RF-VEN-002: validar cliente e itens do pedido.
- RF-VEN-003: verificar disponibilidade antes de reservar estoque.
- RF-VEN-004: controlar estados e transições válidas.
- RF-VEN-005: integrar faturamento ao financeiro mediante política.
- RF-VEN-006: registrar cancelamentos e devoluções com rastreabilidade.

### Financeiro
- RF-FIN-001: registrar obrigações a pagar e receber.
- RF-FIN-002: controlar vencimento, valor, situação e origem.
- RF-FIN-003: registrar liquidação parcial ou integral.
- RF-FIN-004: impedir duplicidade de baixa.
- RF-FIN-005: preservar estornos e ajustes auditáveis.
- RF-FIN-006: consultar por período, situação e centro de custo autorizado.

### Logística e relatórios
- RF-LOG-001: organizar remessas e expedições.
- RF-LOG-002: associar remessas a pedidos e itens de origem.
- RF-LOG-003: registrar eventos de transporte e entrega.
- RF-LOG-004: preservar evidências e ocorrências.
- RF-LOG-005: impedir transições incompatíveis.
- RF-REL-001: oferecer consultas filtráveis e paginadas.
- RF-REL-002: apresentar período, unidade e critérios de cálculo.
- RF-REL-003: respeitar autorização e isolamento empresarial.
- RF-REL-004: limitar exportações e registrar operações sensíveis.

## 4. Requisitos não funcionais

### Segurança
- RNF-SEG-001: autenticar no servidor todo acesso privado.
- RNF-SEG-002: negar acesso quando a permissão não puder ser comprovada.
- RNF-SEG-003: validar escopo empresarial em operações multiempresa.
- RNF-SEG-004: proteger segredos fora do controle de versão.
- RNF-SEG-005: não registrar credenciais ou tokens em logs.
- RNF-SEG-006: tratar falhas sem revelar SQL ou detalhes internos.

### Integridade
- RNF-DAD-001: aplicar restrições referenciais e de unicidade.
- RNF-DAD-002: utilizar representação decimal para valores financeiros.
- RNF-DAD-003: executar operações compostas em transações.
- RNF-DAD-004: versionar mudanças por migrações.
- RNF-DAD-005: definir retenção e descarte por categoria de dado.

### Desempenho
- RNF-DES-001: paginar listagens extensas.
- RNF-DES-002: aplicar índices coerentes com filtros.
- RNF-DES-003: medir latência em cenários representativos.
- RNF-DES-004: evitar consultas N+1.
- RNF-DES-005: estabelecer limites de payload e exportação.

Metas de latência e volume devem ser estabelecidas por linha de base e cenário de carga, não por números arbitrários.

### Manutenibilidade e acessibilidade
- RNF-MAN-001: separar transporte, aplicação, domínio e infraestrutura.
- RNF-MAN-002: documentar contratos e decisões relevantes.
- RNF-MAN-003: automatizar estilo, testes e compilação.
- RNF-MAN-004: evitar dependências cíclicas.
- RNF-ACE-001: permitir navegação por teclado nas jornadas principais.
- RNF-ACE-002: associar rótulos e validações aos campos.
- RNF-ACE-003: comunicar estados sem depender somente de cor.
- RNF-ACE-004: manter hierarquia semântica e contraste adequado.

## 5. Regras transversais

1. Operações empresariais não podem confiar somente no identificador de empresa recebido do navegador.
2. Entidades transacionais devem preservar referência à origem.
3. Alterações de saldo devem possuir trilha de movimentos.
4. Operações financeiras devem preservar histórico de liquidação e estorno.
5. Transições de estado devem ser explícitas e validadas no servidor.
6. Registros referenciados não devem ser removidos sem análise de integridade.
7. Datas, moedas, unidades e arredondamentos devem ter semântica definida.
8. Operações repetidas devem possuir proteção contra duplicidade quando houver risco de reenvio.

## 6. Critérios de aceite e rastreabilidade

Cada história deve possuir critérios observáveis no formato dado/quando/então, incluindo fluxo principal, validações, autorização, limites empresariais, erros esperados, efeitos persistidos e auditoria.

| Requisito | Artefato | Verificação mínima |
|---|---|---|
| Identidade | Rotas e serviços | Credenciais e expiração |
| Isolamento | Dependências e consultas | Testes cruzados |
| Estoque | Serviço e movimentos | Saldo e concorrência |
| Financeiro | Serviços e modelos | Valor, baixa e estorno |
| API | Schemas e rotas | Contrato HTTP |
| Interface | Páginas e serviços | Interação e compilação |

A matriz deve ser atualizada com caminhos reais e identificadores de testes conforme cada requisito for implementado.

## 7. Gestão de mudanças

Mudanças devem registrar motivação, impacto, dependências, risco, compatibilidade e plano de validação. Requisitos obsoletos devem ser marcados como substituídos ou descontinuados, com referência ao sucessor.
