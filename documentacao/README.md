# Central de Engenharia e Documentação Técnica

## Propósito

Esta central reúne especificações, padrões, procedimentos e critérios de engenharia do CS-ERP. Os documentos descrevem arquitetura, implementação observada e evolução pretendida. Em caso de divergência, código, migrações, configurações e testes determinam o comportamento efetivo.

## Mapa documental

| Documento | Conteúdo |
|---|---|
| [Arquitetura](ARQUITETURA.md) | Estilo arquitetural, camadas, domínios e dependências |
| [Especificação de requisitos](ESPECIFICACAO-DE-REQUISITOS.md) | Requisitos funcionais, não funcionais e rastreabilidade |
| [Módulos](MODULOS.md) | Escopo funcional e integrações |
| [Fluxos operacionais](FLUXOS-OPERACIONAIS.md) | Contratos de compras, vendas, estoque, logística, agricultura, indústria, pessoas e administração |
| [Interface e experiência](GUIA-DE-INTERFACE-E-EXPERIENCIA.md) | Identidade visual, componentes, responsividade, acessibilidade e movimento |
| [Plataforma](PLATAFORMA.md) | Identidade e cadastros |
| [Padrões de API](PADROES-DE-API.md) | Convenções HTTP, validação e erros |
| [Modelo de dados](MODELO-DE-DADOS-E-INTEGRIDADE.md) | Persistência, transações e migrações |
| [Controles de acesso](CONTROLES-DE-ACESSO.md) | Autorização e isolamento |
| [Segurança](SEGURANCA.md) | Controles e limitações conhecidos |
| [Análise de ameaças](SEGURANCA-E-AMEACAS.md) | Ativos, ameaças e mitigação |
| [Estratégia de qualidade](ESTRATEGIA-DE-QUALIDADE.md) | Testes e critérios de aceite |
| [Guia de testes](GUIA-DE-TESTES.md) | Execução local |
| [Qualidade e testes](QUALIDADE-E-TESTES.md) | Pipeline e verificações |
| [Operação e monitoramento](OPERACAO-E-MONITORAMENTO.md) | Saúde, logs e diagnóstico |
| [Operação e continuidade](OPERACAO-E-CONTINUIDADE.md) | Backup, restauração e incidentes |
| [Implantação segura](IMPLANTACAO-SEGURA.md) | Configuração e publicação |
| [Backup](ROTINA-DE-BACKUP.md) | Proteção e recuperação |
| [Resposta a incidentes](RESPOSTA-A-INCIDENTES.md) | Tratamento de eventos |

## Convenções de engenharia

1. Use identificadores estáveis para requisitos, endpoints, eventos e decisões.
2. Documente premissas, restrições, alternativas e consequências.
3. Não apresente funcionalidades planejadas como implementadas.
4. Não declare teste aprovado sem execução e resultado verificável.
5. Atualize documentos quando contratos ou procedimentos mudarem.
6. Registre riscos residuais e dependências externas.
7. Mantenha exemplos livres de credenciais e dados reais.

## Estados de maturidade

- **Implementado:** existe código e evidência de teste compatível.
- **Parcial:** existe implementação limitada ou lacunas conhecidas.
- **Planejado:** existe especificação, mas não implementação suficiente.
- **Não avaliado:** não há evidência recente para afirmar o estado.

A classificação deve ser aplicada por funcionalidade, não apenas por diretório ou módulo.

## Governança

Mudanças de arquitetura, modelo de dados, segurança, integração ou operação devem atualizar os documentos correspondentes. Alterações de impacto amplo devem registrar decisão arquitetural com contexto, alternativas, decisão, consequências e plano de validação.
