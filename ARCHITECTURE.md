# Arquitetura de Software do CS-ERP

## 1. Finalidade e autoridade

Este documento estabelece a arquitetura de referência: decomposição lógica, fronteiras de domínio, responsabilidades, fluxo de execução, persistência, segurança, integração, implantação e evolução. Deve ser lido em conjunto com o código, migrações Alembic, configurações e testes. Em caso de divergência, o comportamento efetivo é determinado pelos artefatos executáveis. Uma capacidade planejada não deve ser interpretada como funcionalidade disponível.

## 2. Contexto do produto

O CS-ERP é concebido como plataforma integrada de gestão empresarial para centralizar cadastros, processos administrativos, movimentações operacionais e informações gerenciais. A arquitetura deve preservar consistência transacional, isolamento multiempresa, rastreabilidade e evolução incremental.

## 3. Estilo arquitetural

A direção atual é um monólito modular, com aplicações de apresentação e servidor separadas. O servidor utiliza FastAPI/Python; o interface utiliza React, TypeScript e Vite; a persistência de referência utiliza PostgreSQL, SQLAlchemy e Alembic.

A escolha reduz complexidade operacional prematura e mantém operações que exigem consistência no mesmo limite transacional. Microsserviços somente devem ser considerados quando existir evidência de necessidade independente de escala, isolamento de falhas, ciclo de implantação autônomo, restrição regulatória ou autonomia organizacional. A análise deve contabilizar latência, consistência eventual, idempotência, retentativas, observabilidade, segurança entre serviços e custo operacional.

## 4. Visão de contexto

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

O navegador não possui autoridade sobre identidade, escopo empresarial, estado financeiro ou saldo de estoque. A API valida autenticação, autorização, integridade e regras de negócio antes de executar alterações.

## 5. Camadas e responsabilidades

| Camada | Responsabilidade | Limite arquitetural |
|---|---|---|
| Transporte | HTTP, schemas, autenticação e serialização | Não concentrar regra de negócio |
| Aplicação | Orquestração de casos de uso e transações | Não expor detalhes de infraestrutura |
| Domínio | Invariantes, estados e políticas | Independência do transporte |
| Infraestrutura | Banco, integrações e configuração | Implementar contratos definidos |
| Apresentação | Páginas, componentes e navegação | Não ser autoridade de acesso |
| Compartilhada | Segurança, observabilidade e utilitários | Evitar abstrações sem consumidores |

Controladores devem permanecer coesos. Regras como impedir saída de estoque superior ao saldo disponível ou associação de filial a empresa incompatível devem ser verificadas no servidor e cobertas por testes.

## 6. Fronteiras de domínio

| Domínio | Responsabilidade | Integrações de referência |
|---|---|---|
| Plataforma | Empresas, filiais, usuários e papéis | Identidade e persistência |
| Cadastros | Clientes, fornecedores e produtos | Plataforma |
| Estoque | Depósitos, saldos e movimentos | Cadastros |
| Compras | Solicitações, cotações, pedidos e recebimentos | Estoque e financeiro |
| Vendas | Propostas, pedidos e atendimento | Estoque e financeiro |
| Financeiro | Obrigações, liquidações e lançamentos | Cadastros |
| Logística | Expedição, rotas e entregas | Vendas e estoque |
| Pessoas | Estrutura administrativa | Plataforma |
| Relatórios | Consultas e indicadores | Interfaces de leitura |
| Integrações | Comunicação com provedores externos | Contratos explícitos |

A tabela representa organização-alvo; a presença de um domínio não comprova que seus casos de uso estejam implementados.

## 7. Regras de dependência

1. Um domínio não deve alterar diretamente modelos privados de outro domínio.
2. Consultas cruzadas devem utilizar interfaces de leitura ou serviços publicados.
3. Operações multi domínio devem declarar o proprietário da transação e as invariantes preservadas.
4. Dependências devem apontar para contratos estáveis e evitar ciclos.
5. Eventos internos devem possuir nome, versão, produtor, consumidores e política de repetição.
6. Filas e mensageria somente devem ser introduzidas quando houver requisito operacional verificável.

## 8. Fluxo de requisição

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

O fluxo é conceitual e deve ser confirmado por rota da API.

## 9. Persistência e consistência

PostgreSQL é o repositório transacional de referência. SQLAlchemy mapeia entidades e consultas; Alembic controla a evolução do esquema. Mudanças estruturais devem ser entregues por migrações versionadas, revisadas e testadas em banco compatível com o ambiente-alvo.

Requisitos:
- chaves estrangeiras e restrições de unicidade coerentes;
- valores monetários em tipos decimais;
- quantidades com precisão e unidade definidas;
- datas com semântica de fuso horário;
- transações com limites explícitos;
- histórico preservado para movimentos financeiros e de estoque;
- índices justificados por consultas e planos de execução.

A leitura de saldo seguida de gravação não garante consistência sob concorrência. Operações críticas devem avaliar bloqueios, isolamento transacional, restrições e atualização atômica. Testes concorrentes devem demonstrar preservação das invariantes.

## 10. Isolamento multiempresa

O contexto empresarial deve derivar da identidade autenticada e de associações verificadas no servidor. Identificadores enviados pelo navegador são dados de entrada, não provas de autorização. Consultas devem limitar resultados ao escopo autorizado antes da serialização. Testes negativos entre empresas distintas são requisito de regressão.

## 11. Interface

A interface deve separar páginas, componentes, serviços HTTP, tipos, estilos e estado compartilhado. A camada de serviços centraliza configuração HTTP, serialização e tratamento de erros. Tipos TypeScript não substituem validação no servidor. Estados de carregamento, falha, vazio, sucesso e ausência de permissão devem ser representados explicitamente.

## 12. Segurança e observabilidade

A segurança deve contemplar autenticação, autorização, isolamento, validação, proteção de segredos, tratamento de erros, auditoria e atualização de dependências. Controles futuros, como MFA, revogação de sessão e rate limiting, não devem ser descritos como ativos sem evidência.

Logs estruturados devem permitir correlação e diagnóstico sem registrar senhas, tokens ou dados pessoais desnecessários. Liveness indica que o processo responde; readiness verifica se dependências essenciais permitem atender tráfego.

## 13. Testes e implantação

A estratégia deve contemplar testes unitários, integração, API, interface, ponta a ponta, segurança, concorrência e migração. A CI comprova somente os comandos configurados, não homologação ou prontidão para produção.

Ambientes devem possuir configurações e credenciais independentes. Antes de publicar, verificar migrações, HTTPS, CORS, conectividade, cópia de segurança, restauração, verificações de integridade e plano de reversão.

## 14. Critérios de conclusão de módulo

Um módulo somente pode ser considerado concluído quando requisitos estiverem definidos; regras e estados documentados; modelos e migrações revisados; rota da APIs validados; autorização e isolamento testados; interface integrada quando aplicável; tratamento de falhas e observabilidade adequados; testes executados; documentação atualizada; e evidências disponíveis.

## 15. Documentos relacionados

- [Requisitos](documentacao/ESPECIFICACAO-DE-REQUISITOS.md)
- [Modelo de dados](documentacao/MODELO-DE-DADOS-E-INTEGRIDADE.md)
- [Segurança](documentacao/SEGURANCA-E-AMEACAS.md)
- [Operação](documentacao/OPERACAO-E-CONTINUIDADE.md)
- [Qualidade](documentacao/ESTRATEGIA-DE-QUALIDADE.md)
