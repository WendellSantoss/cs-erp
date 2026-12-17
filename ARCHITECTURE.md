# Visão arquitetural

## Objetivo

Este documento registra a visão arquitetural de alto nível do CS-ERP. A implementação evolui continuamente; detalhes concretos devem ser confirmados no código e nas configurações do repositório.

## Estilo arquitetural

A direção atual é um monólito modular: uma aplicação implantável, organizada em domínios e componentes com responsabilidades delimitadas. Essa abordagem busca reduzir complexidade operacional sem abandonar a separação lógica entre módulos.

## Visão de contexto

```text
Pessoa usuária
     |
Navegador web
     |
Frontend React + TypeScript
     | HTTP / JSON
API FastAPI
     |
Serviços e regras de domínio
     |
SQLAlchemy
     |
PostgreSQL
```

## Camadas e responsabilidades

| Camada | Responsabilidade |
|---|---|
| Interface | Páginas, componentes, formulários e navegação |
| API | Rotas HTTP, validação de contratos e autenticação |
| Aplicação | Coordenação dos casos de uso |
| Domínio | Regras e invariantes empresariais |
| Persistência | Modelos, consultas, transações e migrações |
| Operação | Configuração, contêineres, logs e automações |

## Diretrizes

- Aplicar autorização no backend em todas as operações protegidas.
- Garantir que consultas e alterações respeitem o escopo da empresa.
- Manter regras de negócio fora de componentes visuais e controladores HTTP sempre que possível.
- Utilizar transações para operações que precisam preservar consistência.
- Não armazenar segredos no código-fonte.
- Registrar decisões arquiteturais relevantes e suas consequências.
- Cobrir regras críticas com testes automatizados.

## Tecnologias de referência

A base documentada utiliza Python/FastAPI, SQLAlchemy, Alembic, PostgreSQL, React, TypeScript e Vite. Consulte os arquivos de dependências e configurações para as versões efetivamente adotadas.

## Decisões e mudanças

Mudanças arquiteturais devem ser propostas por pull request. Quando uma decisão tiver impacto amplo ou difícil reversão, registre contexto, alternativas consideradas, decisão e consequências em um documento de decisão arquitetural.
