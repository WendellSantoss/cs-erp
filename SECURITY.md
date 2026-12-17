# Política de segurança do cs-erp

## 1. Objetivo e compromisso

A segurança do cs-erp deve ser considerada em todo o ciclo de vida do software: planejamento, implementação, revisão, testes, implantação e operação. Esta política descreve como comunicar vulnerabilidades, quais componentes estão no escopo, como os relatos serão avaliados e quais práticas devem orientar o desenvolvimento.

> **estado de maturidade:** o cs-erp permanece em desenvolvimento ativo. Este documento não representa auditoria independente, certificação de segurança ou declaração de prontidão para processar dados empresariais reais em produção. Os controles existentes são parciais e precisam de validação contínua.

## 2. Comunicação responsável de vulnerabilidades

Não publique detalhes exploráveis em issues, discussões, pull requests ou comentários públicos.

Utilize o recurso privado de relato de vulnerabilidades do github, caso esteja habilitado:
Https://github.com/WendellSantoss/cs-erp/security

Se a opção não estiver disponível, procure um canal privado de contato divulgado pelo mantenedor. Não tente contornar a indisponibilidade publicando uma prova de conceito em área pública.

### Informações recomendadas

Um relato pode conter:

- Resumo do problema;
- Componente, rota ou arquivo afetado;
- Versão, tag ou commit observado;
- Ambiente e pré-condições;
- Impacto potencial sobre confidencialidade, integridade e disponibilidade;
- Passos mínimos para reproduzir em ambiente próprio e autorizado;
- Evidências sanitizadas;
- Mitigação sugerida, se conhecida.

Utilize dados fictícios. Remova senhas, tokens, cookies, chaves, endereços privados, dados pessoais e informações de clientes antes de anexar evidências.

## 3. Escopo técnico

Podem ser comunicadas vulnerabilidades relacionadas a:

### Aplicação e api

- Autenticação, autorização e gerenciamento de sessão;
- Validação de entrada e serialização;
- Exposição indevida de informações em respostas;
- Controles de acesso a registros;
- Falhas de lógica de negócio;
- Execução de operações sem permissão.

### Isolamento e persistência

- Acesso indevido entre empresas ou filiais;
- Consultas que ignoram o escopo organizacional;
- Falhas de integridade referencial;
- Exposição por filtros, relatórios e exportações;
- Migrações que comprometam dados;
- Permissões excessivas no banco de dados.

### Interface e integrações

- Armazenamento indevido de credenciais;
- Exposição de dados no navegador;
- Comunicação insegura com a api;
- Configuração inadequada de cors;
- Integrações que confiam em dados não verificados;
- Tratamento inseguro de erros.

### Infraestrutura e cadeia de fornecimento

- Imagens de contêiner;
- Arquivos de implantação;
- Fluxos de trabalho e permissões de automação;
- Dependências vulneráveis;
- Exposição acidental de segredos;
- Configurações de rede e serviços.

## 4. Atividades não autorizadas

Esta política não autoriza:

- Testes contra sistemas, contas ou dados de terceiros;
- Varreduras agressivas ou testes de carga contra serviços compartilhados;
- Engenharia social, phishing ou tentativa de acesso físico;
- Interrupção intencional de disponibilidade;
- Extração, alteração ou exclusão de dados;
- Exploração além do estritamente necessário para demonstrar o problema;
- Testes em produção sem autorização expressa do responsável pelo ambiente.

Relatos de defeitos sem impacto de segurança podem ser enviados como issues comuns, desde que não exponham dados sensíveis.

## 5. Processo de tratamento

O fluxo esperado para análise é:

1. **recebimento:** registrar o relato e preservar sua confidencialidade;
2. **triagem:** verificar a relação com o projeto e a suficiência das informações;
3. **reprodução:** avaliar o comportamento em ambiente isolado e com dados sintéticos;
4. **análise:** identificar causa, impacto, alcance e pré-condições;
5. **mitigação:** reduzir o risco enquanto a correção definitiva é preparada;
6. **correção:** alterar o código, a configuração ou o procedimento afetado;
7. **regressão:** adicionar testes para reduzir a possibilidade de recorrência;
8. **validação:** revisar a correção e seus possíveis efeitos colaterais;
9. **comunicação:** informar a resolução e coordenar eventual divulgação responsável.

Não existe acordo de nível de serviço (sla) formal nem prazo garantido de resposta neste estágio. A prioridade dependerá da gravidade, da possibilidade de reprodução e dos recursos disponíveis aos mantenedores.

## 6. Avaliação de severidade

A classificação deve considerar impacto, alcance, facilidade de exploração, privilégios exigidos e exposição dos dados.

| Categoria | exemplo conceitual | prioridade indicativa |
|---|---|---|
| Crítica | comprometimento amplo de dados ou controle administrativo | contenção imediata |
| Alta | acesso não autorizado a dados empresariais ou ações privilegiadas | correção prioritária |
| Média | exposição ou alteração limitada, com condições adicionais | planejar correção próxima |
| Baixa | impacto restrito e baixa possibilidade de abuso | registrar e priorizar |

A classificação é orientativa. A decisão final deve considerar o contexto técnico e operacional do caso.

## 7. Divulgação coordenada

Solicita-se que a pessoa responsável pelo relato:

- Aguarde uma oportunidade razoável para análise e correção;
- Não divulgue identificadores, dados ou passos exploráveis antes da mitigação;
- Não explore o problema em sistemas de terceiros;
- Não publique dados obtidos durante a investigação;
- Combine previamente qualquer divulgação coordenada.

O projeto não anuncia programa de recompensa por vulnerabilidades. Não há promessa de pagamento, reconhecimento ou prazo de correção.

## 8. Controles esperados no desenvolvimento

### Identidade e autenticação

- Armazenar senhas com algoritmo de hash apropriado, nunca em texto puro;
- Definir expiração e validação de credenciais;
- Impedir que credenciais sejam registradas em logs;
- Planejar revogação de sessão, recuperação segura de conta e autenticação multifator;
- Aplicar proteção contra tentativas automatizadas de autenticação.

### Autorização

- Validar permissões no servidor em cada operação protegida;
- Aplicar o princípio do menor privilégio;
- Não confiar em identificadores ou permissões enviados pelo navegador;
- Testar caminhos de acesso permitido e negado;
- Revisar rotas após alterações no modelo de papéis.

### Isolamento empresarial

- Derivar o escopo da identidade autenticada;
- Aplicar o escopo em consultas, alterações, exclusões e exportações;
- Impedir que um identificador válido permita acessar registros de outra empresa;
- Criar testes com mais de uma empresa e filial;
- Avaliar tarefas em segundo plano e relatórios, não apenas rotas de consulta.

### Entrada, saída e erros

- Validar formato, tamanho e domínio dos dados;
- Utilizar consultas parametrizadas ou recursos seguros do orm;
- Codificar saídas conforme o contexto;
- Não devolver rastreamentos de pilha ou detalhes internos ao cliente;
- Limitar uploads e validar tipo e conteúdo quando houver suporte a arquivos.

### Banco de dados e infraestrutura

- Utilizar contas de banco com privilégios mínimos;
- Restringir acesso de rede;
- Gerenciar segredos fora do repositório;
- Aplicar migrações de forma controlada;
- Criptografar o tráfego em ambientes publicados;
- Manter backups protegidos e testar sua restauração;
- Atualizar dependências e imagens após revisão de compatibilidade.

## 9. Registros, auditoria e privacidade

Registre eventos suficientes para investigar operações relevantes, sem transformar logs em repositório de dados pessoais ou segredos.

Não registre:

- Senhas e códigos de recuperação;
- Tokens, cookies, chaves privadas e credenciais;
- Dados completos de pagamento;
- Documentos pessoais sem necessidade operacional legítima;
- Conteúdo integral de requisições que possa conter informações confidenciais.

Defina regras de acesso, retenção, integridade e descarte dos registros. Os próprios registros de auditoria são recursos protegidos e não devem ser acessíveis indiscriminadamente.

O uso real do sistema exige avaliação das obrigações legais e contratuais aplicáveis, incluindo a lei geral de proteção de dados pessoais (lgpd), quando pertinente.

## 10. Orientações para implantação e operação

Antes de disponibilizar uma instância:

- Gere segredos exclusivos e fortes;
- Remova credenciais e contas de demonstração;
- Utilize https;
- Restrinja origens permitidas em cors;
- Restrinja o acesso à rede e ao banco de dados;
- Configure backups e teste a restauração;
- Atualize dependências de forma controlada;
- Defina monitoramento e alertas;
- Configure retenção e proteção de logs;
- Documente responsáveis e procedimentos de resposta a incidentes;
- Valide permissões de usuários e serviços;
- Teste o isolamento com contas e empresas distintas.

Não exponha consoles administrativos, bancos de dados ou serviços internos diretamente à internet sem controles adequados.

## 11. Limitações conhecidas e transparência

O código possui mecanismos iniciais de proteção, incluindo hash de senhas com argon2, uso de jwt com expiração e verificações iniciais de identidade, empresa e autorização. A presença desses mecanismos não comprova cobertura completa nem elimina a necessidade de revisão.

Pontos que exigem validação ou evolução:

- Revogação efetiva de tokens e gerenciamento de sessões;
- Autenticação multifator e recuperação segura de conta;
- Limitação de tentativas e proteção contra automação abusiva;
- Revisão sistemática de autorização em todas as rotas;
- Cobertura de isolamento em listagens, relatórios e tarefas;
- Auditoria, retenção e proteção dos registros;
- Testes com postgresql e cenários concorrentes;
- Gestão de segredos e endurecimento da implantação;
- Análise de dependências e imagens;
- Revisão independente e testes de segurança autorizados.

O comportamento de encerramento de sessão e de credenciais deve ser conferido no código e nos testes da versão utilizada. Descartar um token no navegador não significa, necessariamente, revogar uma credencial já emitida no servidor.

## 12. Segurança nas contribuições

Pull requests que alterem áreas sensíveis devem explicar:

- Quais ativos e dados são afetados;
- Quais permissões são necessárias;
- Como o escopo empresarial é aplicado;
- Quais cenários negativos foram testados;
- Se há mudança de configuração ou migração;
- Como a alteração será monitorada;
- Quais limitações permanecem.

Consulte [CONTRIBUTING.md](CONTRIBUTING.md), [revisão de segurança](documentacao/revisao-de-seguranca.md) e [resposta a incidentes](documentacao/resposta-a-incidentes.md).

## 13. Resposta a incidentes

Em caso de suspeita de incidente em uma instância:

1. Preserve evidências sem ampliar o acesso aos dados;
2. Identifique sistemas e contas potencialmente afetados;
3. Contenha o acesso comprometido de forma controlada;
4. Preserve os registros relevantes;
5. Revogue ou substitua credenciais expostas;
6. Avalie a integridade de dados e serviços;
7. Restaure a operação somente após validação;
8. Documente causa, impacto e ações preventivas.

A resposta deve ser conduzida pelo responsável pelo ambiente, considerando obrigações legais, contratuais e de comunicação aplicáveis.

## 14. Atualização desta política

Mudanças relevantes nesta política devem ser registradas no histórico do repositório. Consulte o histórico do git para identificar a versão e o commit correspondentes.

---
**repositório:** https://github.com/WendellSantoss/cs-erp  
**canal de relato:** recurso privado de segurança do github, se habilitado  
**documento:** política de segurança  
**idioma:** português