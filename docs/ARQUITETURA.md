# Arquitetura do CS-ERP

## Estilo arquitetural
O sistema começa como um **monólito modular**. Backend e frontend são aplicações separadas; os domínios de negócio permanecem em módulos com limites explícitos. Isso reduz a complexidade operacional inicial e permite evoluir módulos isoladamente quando houver necessidade comprovada.

## Visão de alto nível
```mermaid
flowchart TD
    U[Usuário] --> WEB[Frontend React]
    WEB --> API[API FastAPI]
    API --> IAM[Identidade e permissões]
    API --> DOM[Camada de módulos]
    DOM --> FIN[Financeiro]
    DOM --> EST[Estoque]
    DOM --> COM[Compras]
    DOM --> VEN[Vendas]
    DOM --> AGR[Agricultura]
    DOM --> IND[Indústria]
    DOM --> OPS[Operações]
    DOM --> DB[(PostgreSQL)]
```

## Camadas do backend
- **API:** contratos HTTP, autenticação, autorização e serialização.
- **Aplicação:** orquestra casos de uso e transações.
- **Domínio:** entidades, políticas e regras de negócio.
- **Infraestrutura:** persistência, integrações e serviços externos.
- **Compartilhado:** auditoria, identificadores, paginação e utilitários.

## Regras
- Um módulo não acessa diretamente tabelas internas de outro módulo.
- Integrações passam por serviços públicos ou eventos internos documentados.
- A camada HTTP não contém regras complexas de negócio.
- Operações financeiras e de estoque são transacionais e auditáveis.
- Toda consulta respeita empresa e unidade autorizadas.

## Frontend
A interface é organizada por funcionalidades. Cada domínio possui suas telas, componentes e tipos; elementos genéricos ficam em `components/`. O backend é a autoridade de permissões.

## Evolução
A separação em serviços independentes só será considerada quando escala, autonomia de equipes ou disponibilidade justificarem o custo adicional.
