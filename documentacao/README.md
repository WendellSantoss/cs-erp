# central de engenharia e documentação técnica

## propósito

esta central reúne especificações, padrões, procedimentos e critérios de engenharia do cs-erp. os documentos descrevem arquitetura, implementação observada e evolução pretendida. em caso de divergência, código, migrações, configurações e testes determinam o comportamento efetivo.

## mapa documental

| documento | conteúdo |
|---|---|
| [arquitetura](arquitetura.md) | estilo arquitetural, camadas, domínios e dependências |
| [especificação de requisitos](especificacao-de-requisitos.md) | requisitos funcionais, não funcionais e rastreabilidade |
| [módulos](modulos.md) | escopo funcional e integrações |
| [fluxos operacionais](fluxos-operacionais.md) | contratos de compras, vendas, estoque, logística, agricultura, indústria, pessoas e administração |
| [interface e experiência](guia-de-interface-e-experiencia.md) | identidade visual, componentes, responsividade, acessibilidade e movimento |
| [plataforma](plataforma.md) | identidade e cadastros |
| [padrões de api](padroes-de-api.md) | convenções http, validação e erros |
| [modelo de dados](modelo-de-dados-e-integridade.md) | persistência, transações e migrações |
| [controles de acesso](controles-de-acesso.md) | autorização e isolamento |
| [segurança](seguranca.md) | controles e limitações conhecidos |
| [análise de ameaças](seguranca-e-ameacas.md) | ativos, ameaças e mitigação |
| [estratégia de qualidade](estrategia-de-qualidade.md) | testes e critérios de aceite |
| [guia de testes](guia-de-testes.md) | execução local |
| [qualidade e testes](qualidade-e-testes.md) | pipeline e verificações |
| [operação e monitoramento](operacao-e-monitoramento.md) | saúde, logs e diagnóstico |
| [operação e continuidade](operacao-e-continuidade.md) | backup, restauração e incidentes |
| [implantação segura](implantacao-segura.md) | configuração e publicação |
| [backup](rotina-de-backup.md) | proteção e recuperação |
| [resposta a incidentes](resposta-a-incidentes.md) | tratamento de eventos |

## convenções de engenharia

1. use identificadores estáveis para requisitos, endpoints, eventos e decisões.
2. documente premissas, restrições, alternativas e consequências.
3. não apresente funcionalidades planejadas como implementadas.
4. não declare teste aprovado sem execução e resultado verificável.
5. atualize documentos quando contratos ou procedimentos mudarem.
6. registre riscos residuais e dependências externas.
7. mantenha exemplos livres de credenciais e dados reais.

## estados de maturidade

- **implementado:** existe código e evidência de teste compatível.
- **parcial:** existe implementação limitada ou lacunas conhecidas.
- **planejado:** existe especificação, mas não implementação suficiente.
- **não avaliado:** não há evidência recente para afirmar o estado.

a classificação deve ser aplicada por funcionalidade, não apenas por diretório ou módulo.

## governança

mudanças de arquitetura, modelo de dados, segurança, integração ou operação devem atualizar os documentos correspondentes. alterações de impacto amplo devem registrar decisão arquitetural com contexto, alternativas, decisão, consequências e plano de validação.
