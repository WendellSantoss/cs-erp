# arquitetura do cs-erp

## estilo arquitetural
o sistema começa como um **monólito modular**. backend e frontend são aplicações separadas; os domínios de negócio permanecem em módulos com limites explícitos. isso reduz a complexidade operacional inicial e permite evoluir módulos isoladamente quando houver necessidade comprovada.

## visão de alto nível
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

## camadas do backend
- **api:** contratos http, autenticação, autorização e serialização.
- **aplicação:** orquestra casos de uso e transações.
- **domínio:** entidades, políticas e regras de negócio.
- **infraestrutura:** persistência, integrações e serviços externos.
- **compartilhado:** auditoria, identificadores, paginação e utilitários.

## regras
- um módulo não acessa diretamente tabelas internas de outro módulo.
- integrações passam por serviços públicos ou eventos internos documentados.
- a camada http não contém regras complexas de negócio.
- operações financeiras e de estoque são transacionais e auditáveis.
- toda consulta respeita empresa e unidade autorizadas.

## frontend
a interface é organizada por funcionalidades. cada domínio possui suas telas, componentes e tipos; elementos genéricos ficam em `components/`. o backend é a autoridade de permissões.

## evolução
a separação em serviços independentes só será considerada quando escala, autonomia de equipes ou disponibilidade justificarem o custo adicional.
