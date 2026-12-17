# arquitetura de software do cs-erp

## 1. finalidade e autoridade

este documento estabelece a arquitetura de referência: decomposição lógica, fronteiras de domínio, responsabilidades, fluxo de execução, persistência, segurança, integração, implantação e evolução. deve ser lido em conjunto com o código, migrações alembic, configurações e testes. em caso de divergência, o comportamento efetivo é determinado pelos artefatos executáveis. uma capacidade planejada não deve ser interpretada como funcionalidade disponível.

## 2. contexto do produto

o cs-erp é concebido como plataforma integrada de gestão empresarial para centralizar cadastros, processos administrativos, movimentações operacionais e informações gerenciais. a arquitetura deve preservar consistência transacional, isolamento multiempresa, rastreabilidade e evolução incremental.

## 3. estilo arquitetural

a direção atual é um monólito modular, com aplicações de apresentação e servidor separadas. o servidor utiliza fastapi/python; o interface utiliza react, typescript e vite; a persistência de referência utiliza postgresql, sqlalchemy e alembic.

a escolha reduz complexidade operacional prematura e mantém operações que exigem consistência no mesmo limite transacional. microsserviços somente devem ser considerados quando existir evidência de necessidade independente de escala, isolamento de falhas, ciclo de implantação autônomo, restrição regulatória ou autonomia organizacional. a análise deve contabilizar latência, consistência eventual, idempotência, retentativas, observabilidade, segurança entre serviços e custo operacional.

## 4. visão de contexto

```mermaid
flowchart TB
 U[Usuário empresarial] --> B[Navegador]
 B --> F[Interface React e TypeScript]
 F -->|HTTPS e JSON| A[API FastAPI]
 A --> S[Serviços de aplicação]
 S --> D[Domínios de negócio]
 D --> O[SQLAlchemy]
 O --> DB[(PostgreSQL)]
 A --> L[Logs e auditoria]
```

o navegador não possui autoridade sobre identidade, escopo empresarial, estado financeiro ou saldo de estoque. a api valida autenticação, autorização, integridade e regras de negócio antes de executar alterações.

## 5. camadas e responsabilidades

| camada | responsabilidade | limite arquitetural |
|---|---|---|
| transporte | http, schemas, autenticação e serialização | não concentrar regra de negócio |
| aplicação | orquestração de casos de uso e transações | não expor detalhes de infraestrutura |
| domínio | invariantes, estados e políticas | independência do transporte |
| infraestrutura | banco, integrações e configuração | implementar contratos definidos |
| apresentação | páginas, componentes e navegação | não ser autoridade de acesso |
| compartilhada | segurança, observabilidade e utilitários | evitar abstrações sem consumidores |

controladores devem permanecer coesos. regras como impedir saída de estoque superior ao saldo disponível ou associação de filial a empresa incompatível devem ser verificadas no servidor e cobertas por testes.

## 6. fronteiras de domínio

| domínio | responsabilidade | integrações de referência |
|---|---|---|
| plataforma | empresas, filiais, usuários e papéis | identidade e persistência |
| cadastros | clientes, fornecedores e produtos | plataforma |
| estoque | depósitos, saldos e movimentos | cadastros |
| compras | solicitações, cotações, pedidos e recebimentos | estoque e financeiro |
| vendas | propostas, pedidos e atendimento | estoque e financeiro |
| financeiro | obrigações, liquidações e lançamentos | cadastros |
| logística | expedição, rotas e entregas | vendas e estoque |
| pessoas | estrutura administrativa | plataforma |
| relatórios | consultas e indicadores | interfaces de leitura |
| integrações | comunicação com provedores externos | contratos explícitos |

a tabela representa organização-alvo; a presença de um domínio não comprova que seus casos de uso estejam implementados.

## 7. regras de dependência

1. um domínio não deve alterar diretamente modelos privados de outro domínio.
2. consultas cruzadas devem utilizar interfaces de leitura ou serviços publicados.
3. operações multi domínio devem declarar o proprietário da transação e as invariantes preservadas.
4. dependências devem apontar para contratos estáveis e evitar ciclos.
5. eventos internos devem possuir nome, versão, produtor, consumidores e política de repetição.
6. filas e mensageria somente devem ser introduzidas quando houver requisito operacional verificável.

## 8. fluxo de requisição

```mermaid
sequenceDiagram
 participant C as Cliente
 participant R as Rota FastAPI
 participant A as Autorização
 participant S as Serviço
 participant D as Domínio
 participant P as Persistência
 C->>R: Requisição HTTP
 R->>A: Validar identidade e escopo
 A-->>R: Contexto autenticado
 R->>S: Invocar caso de uso
 S->>D: Validar invariantes
 S->>P: Operação transacional
 P-->>S: Resultado
 S-->>R: Resultado do caso de uso
 R-->>C: Resposta serializada
```

o fluxo é conceitual e deve ser confirmado por rota da api.

## 9. persistência e consistência

postgresql é o repositório transacional de referência. sqlalchemy mapeia entidades e consultas; alembic controla a evolução do esquema. mudanças estruturais devem ser entregues por migrações versionadas, revisadas e testadas em banco compatível com o ambiente-alvo.

requisitos:
- chaves estrangeiras e restrições de unicidade coerentes;
- valores monetários em tipos decimais;
- quantidades com precisão e unidade definidas;
- datas com semântica de fuso horário;
- transações com limites explícitos;
- histórico preservado para movimentos financeiros e de estoque;
- índices justificados por consultas e planos de execução.

a leitura de saldo seguida de gravação não garante consistência sob concorrência. operações críticas devem avaliar bloqueios, isolamento transacional, restrições e atualização atômica. testes concorrentes devem demonstrar preservação das invariantes.

## 10. isolamento multiempresa

o contexto empresarial deve derivar da identidade autenticada e de associações verificadas no servidor. identificadores enviados pelo navegador são dados de entrada, não provas de autorização. consultas devem limitar resultados ao escopo autorizado antes da serialização. testes negativos entre empresas distintas são requisito de regressão.

## 11. interface

a interface deve separar páginas, componentes, serviços http, tipos, estilos e estado compartilhado. a camada de serviços centraliza configuração http, serialização e tratamento de erros. tipos typescript não substituem validação no servidor. estados de carregamento, falha, vazio, sucesso e ausência de permissão devem ser representados explicitamente.

## 12. segurança e observabilidade

a segurança deve contemplar autenticação, autorização, isolamento, validação, proteção de segredos, tratamento de erros, auditoria e atualização de dependências. controles futuros, como mfa, revogação de sessão e rate limiting, não devem ser descritos como ativos sem evidência.

logs estruturados devem permitir correlação e diagnóstico sem registrar senhas, tokens ou dados pessoais desnecessários. liveness indica que o processo responde; readiness verifica se dependências essenciais permitem atender tráfego.

## 13. testes e implantação

a estratégia deve contemplar testes unitários, integração, api, interface, ponta a ponta, segurança, concorrência e migração. a ci comprova somente os comandos configurados, não homologação ou prontidão para produção.

ambientes devem possuir configurações e credenciais independentes. antes de publicar, verificar migrações, https, cors, conectividade, cópia de segurança, restauração, verificações de integridade e plano de reversão.

## 14. critérios de conclusão de módulo

um módulo somente pode ser considerado concluído quando requisitos estiverem definidos; regras e estados documentados; modelos e migrações revisados; rota da apis validados; autorização e isolamento testados; interface integrada quando aplicável; tratamento de falhas e observabilidade adequados; testes executados; documentação atualizada; e evidências disponíveis.

## 15. documentos relacionados

- [requisitos](documentacao/especificacao-de-requisitos.md)
- [modelo de dados](documentacao/modelo-de-dados-e-integridade.md)
- [segurança](documentacao/seguranca-e-ameacas.md)
- [operação](documentacao/operacao-e-continuidade.md)
- [qualidade](documentacao/estrategia-de-qualidade.md)
