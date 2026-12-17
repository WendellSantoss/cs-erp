# política de segurança do cs-erp

## 1. objetivo e compromisso

a segurança do cs-erp deve ser considerada em todo o ciclo de vida do software: planejamento, implementação, revisão, testes, implantação e operação. esta política descreve como comunicar vulnerabilidades, quais componentes estão no escopo, como os relatos serão avaliados e quais práticas devem orientar o desenvolvimento.

> **estado de maturidade:** o cs-erp permanece em desenvolvimento ativo. este documento não representa auditoria independente, certificação de segurança ou declaração de prontidão para processar dados empresariais reais em produção. os controles existentes são parciais e precisam de validação contínua.

## 2. comunicação responsável de vulnerabilidades

não publique detalhes exploráveis em issues, discussões, pull requests ou comentários públicos.

utilize o recurso privado de relato de vulnerabilidades do github, caso esteja habilitado:
https://github.com/WendellSantoss/cs-erp/security

se a opção não estiver disponível, procure um canal privado de contato divulgado pelo mantenedor. não tente contornar a indisponibilidade publicando uma prova de conceito em área pública.

### informações recomendadas

um relato pode conter:

- resumo do problema;
- componente, rota ou arquivo afetado;
- versão, tag ou commit observado;
- ambiente e pré-condições;
- impacto potencial sobre confidencialidade, integridade e disponibilidade;
- passos mínimos para reproduzir em ambiente próprio e autorizado;
- evidências sanitizadas;
- mitigação sugerida, se conhecida.

utilize dados fictícios. remova senhas, tokens, cookies, chaves, endereços privados, dados pessoais e informações de clientes antes de anexar evidências.

## 3. escopo técnico

podem ser comunicadas vulnerabilidades relacionadas a:

### aplicação e api

- autenticação, autorização e gerenciamento de sessão;
- validação de entrada e serialização;
- exposição indevida de informações em respostas;
- controles de acesso a registros;
- falhas de lógica de negócio;
- execução de operações sem permissão.

### isolamento e persistência

- acesso indevido entre empresas ou filiais;
- consultas que ignoram o escopo organizacional;
- falhas de integridade referencial;
- exposição por filtros, relatórios e exportações;
- migrações que comprometam dados;
- permissões excessivas no banco de dados.

### interface e integrações

- armazenamento indevido de credenciais;
- exposição de dados no navegador;
- comunicação insegura com a api;
- configuração inadequada de cors;
- integrações que confiam em dados não verificados;
- tratamento inseguro de erros.

### infraestrutura e cadeia de fornecimento

- imagens de contêiner;
- arquivos de implantação;
- fluxos de trabalho e permissões de automação;
- dependências vulneráveis;
- exposição acidental de segredos;
- configurações de rede e serviços.

## 4. atividades não autorizadas

esta política não autoriza:

- testes contra sistemas, contas ou dados de terceiros;
- varreduras agressivas ou testes de carga contra serviços compartilhados;
- engenharia social, phishing ou tentativa de acesso físico;
- interrupção intencional de disponibilidade;
- extração, alteração ou exclusão de dados;
- exploração além do estritamente necessário para demonstrar o problema;
- testes em produção sem autorização expressa do responsável pelo ambiente.

relatos de defeitos sem impacto de segurança podem ser enviados como issues comuns, desde que não exponham dados sensíveis.

## 5. processo de tratamento

o fluxo esperado para análise é:

1. **recebimento:** registrar o relato e preservar sua confidencialidade;
2. **triagem:** verificar a relação com o projeto e a suficiência das informações;
3. **reprodução:** avaliar o comportamento em ambiente isolado e com dados sintéticos;
4. **análise:** identificar causa, impacto, alcance e pré-condições;
5. **mitigação:** reduzir o risco enquanto a correção definitiva é preparada;
6. **correção:** alterar o código, a configuração ou o procedimento afetado;
7. **regressão:** adicionar testes para reduzir a possibilidade de recorrência;
8. **validação:** revisar a correção e seus possíveis efeitos colaterais;
9. **comunicação:** informar a resolução e coordenar eventual divulgação responsável.

não existe acordo de nível de serviço (sla) formal nem prazo garantido de resposta neste estágio. a prioridade dependerá da gravidade, da possibilidade de reprodução e dos recursos disponíveis aos mantenedores.

## 6. avaliação de severidade

a classificação deve considerar impacto, alcance, facilidade de exploração, privilégios exigidos e exposição dos dados.

| categoria | exemplo conceitual | prioridade indicativa |
|---|---|---|
| crítica | comprometimento amplo de dados ou controle administrativo | contenção imediata |
| alta | acesso não autorizado a dados empresariais ou ações privilegiadas | correção prioritária |
| média | exposição ou alteração limitada, com condições adicionais | planejar correção próxima |
| baixa | impacto restrito e baixa possibilidade de abuso | registrar e priorizar |

a classificação é orientativa. a decisão final deve considerar o contexto técnico e operacional do caso.

## 7. divulgação coordenada

solicita-se que a pessoa responsável pelo relato:

- aguarde uma oportunidade razoável para análise e correção;
- não divulgue identificadores, dados ou passos exploráveis antes da mitigação;
- não explore o problema em sistemas de terceiros;
- não publique dados obtidos durante a investigação;
- combine previamente qualquer divulgação coordenada.

o projeto não anuncia programa de recompensa por vulnerabilidades. não há promessa de pagamento, reconhecimento ou prazo de correção.

## 8. controles esperados no desenvolvimento

### identidade e autenticação

- armazenar senhas com algoritmo de hash apropriado, nunca em texto puro;
- definir expiração e validação de credenciais;
- impedir que credenciais sejam registradas em logs;
- planejar revogação de sessão, recuperação segura de conta e autenticação multifator;
- aplicar proteção contra tentativas automatizadas de autenticação.

### autorização

- validar permissões no servidor em cada operação protegida;
- aplicar o princípio do menor privilégio;
- não confiar em identificadores ou permissões enviados pelo navegador;
- testar caminhos de acesso permitido e negado;
- revisar rotas após alterações no modelo de papéis.

### isolamento empresarial

- derivar o escopo da identidade autenticada;
- aplicar o escopo em consultas, alterações, exclusões e exportações;
- impedir que um identificador válido permita acessar registros de outra empresa;
- criar testes com mais de uma empresa e filial;
- avaliar tarefas em segundo plano e relatórios, não apenas rotas de consulta.

### entrada, saída e erros

- validar formato, tamanho e domínio dos dados;
- utilizar consultas parametrizadas ou recursos seguros do orm;
- codificar saídas conforme o contexto;
- não devolver rastreamentos de pilha ou detalhes internos ao cliente;
- limitar uploads e validar tipo e conteúdo quando houver suporte a arquivos.

### banco de dados e infraestrutura

- utilizar contas de banco com privilégios mínimos;
- restringir acesso de rede;
- gerenciar segredos fora do repositório;
- aplicar migrações de forma controlada;
- criptografar o tráfego em ambientes publicados;
- manter backups protegidos e testar sua restauração;
- atualizar dependências e imagens após revisão de compatibilidade.

## 9. registros, auditoria e privacidade

registre eventos suficientes para investigar operações relevantes, sem transformar logs em repositório de dados pessoais ou segredos.

não registre:

- senhas e códigos de recuperação;
- tokens, cookies, chaves privadas e credenciais;
- dados completos de pagamento;
- documentos pessoais sem necessidade operacional legítima;
- conteúdo integral de requisições que possa conter informações confidenciais.

defina regras de acesso, retenção, integridade e descarte dos registros. os próprios registros de auditoria são recursos protegidos e não devem ser acessíveis indiscriminadamente.

o uso real do sistema exige avaliação das obrigações legais e contratuais aplicáveis, incluindo a lei geral de proteção de dados pessoais (lgpd), quando pertinente.

## 10. orientações para implantação e operação

antes de disponibilizar uma instância:

- gere segredos exclusivos e fortes;
- remova credenciais e contas de demonstração;
- utilize https;
- restrinja origens permitidas em cors;
- restrinja o acesso à rede e ao banco de dados;
- configure backups e teste a restauração;
- atualize dependências de forma controlada;
- defina monitoramento e alertas;
- configure retenção e proteção de logs;
- documente responsáveis e procedimentos de resposta a incidentes;
- valide permissões de usuários e serviços;
- teste o isolamento com contas e empresas distintas.

não exponha consoles administrativos, bancos de dados ou serviços internos diretamente à internet sem controles adequados.

## 11. limitações conhecidas e transparência

o código possui mecanismos iniciais de proteção, incluindo hash de senhas com argon2, uso de jwt com expiração e verificações iniciais de identidade, empresa e autorização. a presença desses mecanismos não comprova cobertura completa nem elimina a necessidade de revisão.

pontos que exigem validação ou evolução:

- revogação efetiva de tokens e gerenciamento de sessões;
- autenticação multifator e recuperação segura de conta;
- limitação de tentativas e proteção contra automação abusiva;
- revisão sistemática de autorização em todas as rotas;
- cobertura de isolamento em listagens, relatórios e tarefas;
- auditoria, retenção e proteção dos registros;
- testes com postgresql e cenários concorrentes;
- gestão de segredos e endurecimento da implantação;
- análise de dependências e imagens;
- revisão independente e testes de segurança autorizados.

o comportamento de encerramento de sessão e de credenciais deve ser conferido no código e nos testes da versão utilizada. descartar um token no navegador não significa, necessariamente, revogar uma credencial já emitida no servidor.

## 12. segurança nas contribuições

pull requests que alterem áreas sensíveis devem explicar:

- quais ativos e dados são afetados;
- quais permissões são necessárias;
- como o escopo empresarial é aplicado;
- quais cenários negativos foram testados;
- se há mudança de configuração ou migração;
- como a alteração será monitorada;
- quais limitações permanecem.

consulte [CONTRIBUTING.md](CONTRIBUTING.md), [revisão de segurança](documentacao/revisao-de-seguranca.md) e [resposta a incidentes](documentacao/resposta-a-incidentes.md).

## 13. resposta a incidentes

em caso de suspeita de incidente em uma instância:

1. preserve evidências sem ampliar o acesso aos dados;
2. identifique sistemas e contas potencialmente afetados;
3. contenha o acesso comprometido de forma controlada;
4. preserve os registros relevantes;
5. revogue ou substitua credenciais expostas;
6. avalie a integridade de dados e serviços;
7. restaure a operação somente após validação;
8. documente causa, impacto e ações preventivas.

a resposta deve ser conduzida pelo responsável pelo ambiente, considerando obrigações legais, contratuais e de comunicação aplicáveis.

## 14. atualização desta política

mudanças relevantes nesta política devem ser registradas no histórico do repositório. consulte o histórico do git para identificar a versão e o commit correspondentes.

---
**repositório:** https://github.com/WendellSantoss/cs-erp  
**canal de relato:** recurso privado de segurança do github, se habilitado  
**documento:** política de segurança  
**idioma:** português