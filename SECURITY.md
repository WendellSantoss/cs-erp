# política de segurança do cs-erp

## 1. objetivo e compromisso

a segurança do cs-erp deve ser considerada em todo o ciclo de vida do software: planejamento, implementação, revisão, testes, implantação e operação. esta política descreve como comunicar vulnerabilidades, quais componentes estão no escopo, como os relatos serão avaliados e quais práticas mínimas devem ser adotadas.

> **estado de maturidade:** o cs-erp permanece em desenvolvimento ativo. o projeto não declara possuir auditoria independente, certificação de segurança ou prontidão para processar dados empresariais reais em produção. os controles existentes são parciais e precisam de validação contínua.

## 2. como comunicar uma vulnerabilidade

não publique detalhes exploráveis em issues, discussões, pull requests ou comentários públicos.

utilize o recurso privado de relato de vulnerabilidades do github, se estiver habilitado:
https://github.com/WendellSantoss/cs-erp/security

se a opção não estiver disponível, procure um canal privado de contato divulgado pelo mantenedor. não tente contornar a indisponibilidade publicando uma prova de conceito em área pública.

### informações recomendadas

um relato útil pode conter:
- resumo do problema;
- componente, rota ou arquivo afetado;
- versão, tag ou commit observado;
- ambiente e pré-condições;
- impacto potencial em confidencialidade, integridade e disponibilidade;
- passos mínimos para reproduzir em ambiente próprio e autorizado;
- evidências sanitizadas;
- mitigação sugerida, se conhecida.

utilize dados fictícios. remova credenciais de acesso, senhas, cookies, chaves, endereços privados, dados pessoais e informações de clientes antes de anexar evidências.

## 3. escopo técnico

podem ser reportadas vulnerabilidades relacionadas a:

### aplicação e api
- autenticação, autorização e gerenciamento de sessão;
- validação de entrada e serialização;
- exposição de informações em respostas;
- controles de acesso a registros;
- falhas de lógica de negócio;
- execução de operações sem permissão.

### isolamento e persistência
- acesso entre empresas ou filiais;
- consultas que ignoram escopo organizacional;
- falhas de integridade referencial;
- exposição por filtros, relatórios e exportações;
- migrações que comprometam dados;
- permissões excessivas no banco.

### interface e integrações
- armazenamento indevido de credenciais de acesso;
- exposição de dados no navegador;
- comunicação insegura com a api;
- configuração inadequada de cors;
- integrações que confiam em dados não verificados;
- tratamento inseguro de erros.

### infraestrutura e cadeia de fornecimento
- imagens de contêiner;
- arquivos de implantação;
- workflows e permissões de automação;
- dependências vulneráveis;
- exposição acidental de segredos;
- configurações de rede e serviços.

## 4. atividades fora do escopo

não são autorizados, por esta política:
- testes contra sistemas, contas ou dados de terceiros;
- varreduras agressivas ou testes de carga contra serviços compartilhados;
- engenharia social, phishing ou tentativa de acesso físico;
- interrupção intencional de disponibilidade;
- extração, alteração ou exclusão de dados;
- exploração além do necessário para demonstrar o problema;
- testes em produção sem autorização expressa do responsável pelo ambiente.

relatos de bugs sem impacto de segurança podem ser enviados como issues comuns, desde que não exponham dados sensíveis.

## 5. processo de tratamento

o fluxo esperado é:

1. **recebimento:** registrar o relato e preservar sua confidencialidade.
2. **triagem:** confirmar se o problema está relacionado ao projeto e se há informação suficiente.
3. **reprodução:** avaliar o comportamento em ambiente isolado e com dados sintéticos.
4. **análise:** identificar causa, impacto, alcance e pré-condições.
5. **mitigação:** reduzir o risco enquanto a correção definitiva é preparada.
6. **correção:** alterar o código, configuração ou procedimento afetado.
7. **regressão:** adicionar testes para impedir recorrência.
8. **validação:** revisar a correção e os possíveis efeitos colaterais.
9. **comunicação:** informar a resolução e coordenar divulgação responsável.

não existe sla formal ou prazo garantido de resposta neste estágio. a prioridade dependerá da gravidade, da capacidade de reprodução e dos recursos dos mantenedores.

## 6. avaliação de severidade

a classificação deve considerar impacto, alcance, facilidade de exploração, privilégios exigidos e exposição dos dados.

| categoria | exemplo conceitual | prioridade indicativa |
|---|---|---|
| crítica | comprometimento amplo e direto de dados ou controle administrativo | contenção imediata |
| alta | acesso não autorizado a dados empresariais ou ações privilegiadas | correção prioritária |
| média | exposição ou alteração limitada, com condições adicionais | planejar correção próxima |
| baixa | impacto restrito e baixa possibilidade de abuso | registrar e priorizar |

a classificação é orientativa. um caso específico pode exigir tratamento diferente conforme o contexto.

## 7. divulgação coordenada

solicita-se que quem reportar:
- aguarde oportunidade razoável para análise e correção;
- não divulgue identificadores, dados ou passos exploráveis antes da mitigação;
- não explore o problema em sistemas de terceiros;
- não publique dados obtidos durante a investigação;
- combine previamente qualquer divulgação coordenada.

o projeto não anuncia programa de recompensa por vulnerabilidades. não há promessa de pagamento, reconhecimento ou prazo de correção.

## 8. controles de segurança esperados no desenvolvimento

### identidade e autenticação
- armazenar senhas com algoritmo de hash apropriado, nunca em texto puro.
- definir expiração e validação dos credenciais de acesso.
- evitar registrar credenciais e credenciais de acesso em logs.
- planejar revogação de sessão, recuperação de conta e autenticação multifator.
- aplicar proteção contra tentativas automatizadas de autenticação.

### autorização
- validar permissões no servidor em cada operação protegida.
- aplicar menor privilégio.
- não confiar em identificadores ou permissões enviados pelo navegador.
- testar caminhos de acesso permitido e negado.
- revisar rotas novas e antigas após alterações no modelo de papéis.

### isolamento empresarial
- derivar o escopo da identidade autenticada.
- aplicar o escopo nas consultas, alterações, exclusões e exportações.
- evitar que um identificador válido permita acessar registros de outra empresa.
- criar testes com mais de uma empresa e filial.
- avaliar tarefas em segundo plano e relatórios, não apenas endpoints de consulta.

### entrada, saída e erros
- validar formato, tamanho e domínio dos dados.
- usar consultas parametrizadas ou orm.
- codificar saídas conforme o contexto.
- não devolver stack traces ou detalhes internos ao cliente.
- limitar uploads e validar tipo e conteúdo quando houver suporte a arquivos.

### banco e infraestrutura
- utilizar contas de banco com privilégios mínimos.
- restringir acesso de rede.
- gerenciar segredos fora do repositório.
- aplicar migrações de forma controlada.
- criptografar tráfego em ambientes publicados.
- manter backups protegidos e testar sua restauração.
- atualizar dependências e imagens com revisão de compatibilidade.

## 9. logs, auditoria e privacidade

registre eventos suficientes para investigar operações relevantes, sem transformar logs em repositório de dados pessoais ou segredos.

evite registrar:
- senhas e códigos de recuperação;
- credenciais de acesso, cookies e chaves;
- dados completos de pagamento;
- documentos pessoais sem necessidade;
- payloads integrais que possam conter informações confidenciais.

defina acesso, retenção, integridade e descarte dos registros. a auditoria também é um recurso protegido e não deve ser acessível indiscriminadamente.

o uso real do sistema exige avaliação das obrigações legais e contratuais aplicáveis, incluindo a lgpd quando pertinente.

## 10. orientações para operadores

antes de disponibilizar uma instância:
- gere segredos exclusivos e fortes;
- remova credenciais e contas de demonstração;
- utilize https;
- restrinja cors;
- restrinja rede e acesso ao banco;
- configure backups e teste restauração;
- atualize dependências de forma controlada;
- defina monitoramento e alertas;
- configure retenção de logs;
- documente responsáveis e procedimentos de incidente;
- valide permissões de usuários e serviços;
- teste o isolamento com contas e empresas distintas.

não exponha consoles administrativos, bancos ou serviços internos diretamente à internet sem controles adequados.

## 11. limitações conhecidas e transparência

o código atual possui controles iniciais, incluindo hash de senhas com argon2, uso de jwt com expiração e verificações iniciais de identidade, empresa e autorização. a presença desses mecanismos não comprova cobertura completa nem elimina a necessidade de revisão.

pontos que exigem validação ou evolução:
- revogação efetiva de credenciais de acesso e gerenciamento de sessões;
- mfa e recuperação segura de conta;
- limitação de tentativas e proteção contra automação abusiva;
- revisão sistemática de autorização em todas as rotas;
- cobertura de isolamento em listagens, relatórios e tarefas;
- auditoria, retenção e proteção dos registros;
- testes com postgresql e cenários concorrentes;
- gestão de segredos e endurecimento de implantação;
- análise de dependências e imagens;
- revisão independente e testes de penetração autorizados.

o comportamento de encerramento de sessão e de credenciais de acesso deve ser conferido no código e nos testes da versão utilizada. não presuma que descartar um token no navegador revogue uma credencial já emitida no servidor.

## 12. segurança nas contribuições

pull requests que alterem áreas sensíveis devem explicar:
- quais ativos e dados são afetados;
- quais permissões são necessárias;
- como o escopo empresarial é aplicado;
- quais cenários negativos foram testados;
- se há mudança de configuração ou migração;
- como a alteração será monitorada;
- quais limitações permanecem.

consulte também [como contribuir](contributing.md), [revisão de segurança](documentacao/revisao-de-seguranca.md) e [resposta a incidentes](documentacao/resposta-a-incidentes.md).

## 13. incidentes e resposta

em caso de suspeita de incidente em uma instância:
1. preserve evidências sem ampliar o acesso aos dados;
2. identifique sistemas e contas potencialmente afetados;
3. contenha o acesso comprometido de forma controlada;
4. preserve logs relevantes;
5. rotacione credenciais expostas;
6. avalie integridade de dados e serviços;
7. restaure a operação somente após validação;
8. documente causa, impacto e ações preventivas.

a resposta deve ser conduzida pelo responsável pelo ambiente, considerando obrigações legais, contratuais e de comunicação aplicáveis.

## 14. atualizações desta política

mudanças relevantes nesta política devem ser registradas no histórico do repositório. consulte o histórico git para identificar a versão e o commit correspondentes.

---

**repositório:** https://github.com/WendellSantoss/cs-erp  
**canal de relato:** avisos de segurança do github / comunicação privada, se habilitada  
**idioma:** português
