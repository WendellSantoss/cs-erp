# Política de Segurança do CS-ERP

## 1. Objetivo e compromisso

A segurança do CS-ERP deve ser considerada em todo o ciclo de vida do software: planejamento, implementação, revisão, testes, implantação e operação. Esta política descreve como comunicar vulnerabilidades, quais componentes estão no escopo, como os relatos serão avaliados e quais práticas mínimas devem ser adotadas.

> **Estado de maturidade:** o CS-ERP permanece em desenvolvimento ativo. O projeto não declara possuir auditoria independente, certificação de segurança ou prontidão para processar dados empresariais reais em produção. Os controles existentes são parciais e precisam de validação contínua.

## 2. Como comunicar uma vulnerabilidade

Não publique detalhes exploráveis em issues, discussões, pull requests ou comentários públicos.

Utilize o recurso privado de relato de vulnerabilidades do GitHub, se estiver habilitado:
https://github.com/WendellSantoss/cs-erp/security

Se a opção não estiver disponível, procure um canal privado de contato divulgado pelo mantenedor. Não tente contornar a indisponibilidade publicando uma prova de conceito em área pública.

### Informações recomendadas

Um relato útil pode conter:
- resumo do problema;
- componente, rota ou arquivo afetado;
- versão, tag ou commit observado;
- ambiente e pré-condições;
- impacto potencial em confidencialidade, integridade e disponibilidade;
- passos mínimos para reproduzir em ambiente próprio e autorizado;
- evidências sanitizadas;
- mitigação sugerida, se conhecida.

Utilize dados fictícios. Remova credenciais de acesso, senhas, cookies, chaves, endereços privados, dados pessoais e informações de clientes antes de anexar evidências.

## 3. Escopo técnico

Podem ser reportadas vulnerabilidades relacionadas a:

### Aplicação e API
- autenticação, autorização e gerenciamento de sessão;
- validação de entrada e serialização;
- exposição de informações em respostas;
- controles de acesso a registros;
- falhas de lógica de negócio;
- execução de operações sem permissão.

### Isolamento e persistência
- acesso entre empresas ou filiais;
- consultas que ignoram escopo organizacional;
- falhas de integridade referencial;
- exposição por filtros, relatórios e exportações;
- migrações que comprometam dados;
- permissões excessivas no banco.

### Interface e integrações
- armazenamento indevido de credenciais de acesso;
- exposição de dados no navegador;
- comunicação insegura com a API;
- configuração inadequada de CORS;
- integrações que confiam em dados não verificados;
- tratamento inseguro de erros.

### Infraestrutura e cadeia de fornecimento
- imagens de contêiner;
- arquivos de implantação;
- workflows e permissões de automação;
- dependências vulneráveis;
- exposição acidental de segredos;
- configurações de rede e serviços.

## 4. Atividades fora do escopo

Não são autorizados, por esta política:
- testes contra sistemas, contas ou dados de terceiros;
- varreduras agressivas ou testes de carga contra serviços compartilhados;
- engenharia social, phishing ou tentativa de acesso físico;
- interrupção intencional de disponibilidade;
- extração, alteração ou exclusão de dados;
- exploração além do necessário para demonstrar o problema;
- testes em produção sem autorização expressa do responsável pelo ambiente.

Relatos de bugs sem impacto de segurança podem ser enviados como issues comuns, desde que não exponham dados sensíveis.

## 5. Processo de tratamento

O fluxo esperado é:

1. **Recebimento:** registrar o relato e preservar sua confidencialidade.
2. **Triagem:** confirmar se o problema está relacionado ao projeto e se há informação suficiente.
3. **Reprodução:** avaliar o comportamento em ambiente isolado e com dados sintéticos.
4. **Análise:** identificar causa, impacto, alcance e pré-condições.
5. **Mitigação:** reduzir o risco enquanto a correção definitiva é preparada.
6. **Correção:** alterar o código, configuração ou procedimento afetado.
7. **Regressão:** adicionar testes para impedir recorrência.
8. **Validação:** revisar a correção e os possíveis efeitos colaterais.
9. **Comunicação:** informar a resolução e coordenar divulgação responsável.

Não existe SLA formal ou prazo garantido de resposta neste estágio. A prioridade dependerá da gravidade, da capacidade de reprodução e dos recursos dos mantenedores.

## 6. Avaliação de severidade

A classificação deve considerar impacto, alcance, facilidade de exploração, privilégios exigidos e exposição dos dados.

| Categoria | Exemplo conceitual | Prioridade indicativa |
|---|---|---|
| Crítica | Comprometimento amplo e direto de dados ou controle administrativo | Contenção imediata |
| Alta | Acesso não autorizado a dados empresariais ou ações privilegiadas | Correção prioritária |
| Média | Exposição ou alteração limitada, com condições adicionais | Planejar correção próxima |
| Baixa | Impacto restrito e baixa possibilidade de abuso | Registrar e priorizar |

A classificação é orientativa. Um caso específico pode exigir tratamento diferente conforme o contexto.

## 7. Divulgação coordenada

Solicita-se que quem reportar:
- aguarde oportunidade razoável para análise e correção;
- não divulgue identificadores, dados ou passos exploráveis antes da mitigação;
- não explore o problema em sistemas de terceiros;
- não publique dados obtidos durante a investigação;
- combine previamente qualquer divulgação coordenada.

O projeto não anuncia programa de recompensa por vulnerabilidades. Não há promessa de pagamento, reconhecimento ou prazo de correção.

## 8. Controles de segurança esperados no desenvolvimento

### Identidade e autenticação
- Armazenar senhas com algoritmo de hash apropriado, nunca em texto puro.
- Definir expiração e validação dos credenciais de acesso.
- Evitar registrar credenciais e credenciais de acesso em logs.
- Planejar revogação de sessão, recuperação de conta e autenticação multifator.
- Aplicar proteção contra tentativas automatizadas de autenticação.

### Autorização
- Validar permissões no servidor em cada operação protegida.
- Aplicar menor privilégio.
- Não confiar em identificadores ou permissões enviados pelo navegador.
- Testar caminhos de acesso permitido e negado.
- Revisar rotas novas e antigas após alterações no modelo de papéis.

### Isolamento empresarial
- Derivar o escopo da identidade autenticada.
- Aplicar o escopo nas consultas, alterações, exclusões e exportações.
- Evitar que um identificador válido permita acessar registros de outra empresa.
- Criar testes com mais de uma empresa e filial.
- Avaliar tarefas em segundo plano e relatórios, não apenas endpoints de consulta.

### Entrada, saída e erros
- Validar formato, tamanho e domínio dos dados.
- Usar consultas parametrizadas ou ORM.
- Codificar saídas conforme o contexto.
- Não devolver stack traces ou detalhes internos ao cliente.
- Limitar uploads e validar tipo e conteúdo quando houver suporte a arquivos.

### Banco e infraestrutura
- Utilizar contas de banco com privilégios mínimos.
- Restringir acesso de rede.
- Gerenciar segredos fora do repositório.
- Aplicar migrações de forma controlada.
- Criptografar tráfego em ambientes publicados.
- Manter backups protegidos e testar sua restauração.
- Atualizar dependências e imagens com revisão de compatibilidade.

## 9. Logs, auditoria e privacidade

Registre eventos suficientes para investigar operações relevantes, sem transformar logs em repositório de dados pessoais ou segredos.

Evite registrar:
- senhas e códigos de recuperação;
- credenciais de acesso, cookies e chaves;
- dados completos de pagamento;
- documentos pessoais sem necessidade;
- payloads integrais que possam conter informações confidenciais.

Defina acesso, retenção, integridade e descarte dos registros. A auditoria também é um recurso protegido e não deve ser acessível indiscriminadamente.

O uso real do sistema exige avaliação das obrigações legais e contratuais aplicáveis, incluindo a LGPD quando pertinente.

## 10. Orientações para operadores

Antes de disponibilizar uma instância:
- gere segredos exclusivos e fortes;
- remova credenciais e contas de demonstração;
- utilize HTTPS;
- restrinja CORS;
- restrinja rede e acesso ao banco;
- configure backups e teste restauração;
- atualize dependências de forma controlada;
- defina monitoramento e alertas;
- configure retenção de logs;
- documente responsáveis e procedimentos de incidente;
- valide permissões de usuários e serviços;
- teste o isolamento com contas e empresas distintas.

Não exponha consoles administrativos, bancos ou serviços internos diretamente à internet sem controles adequados.

## 11. Limitações conhecidas e transparência

O código atual possui controles iniciais, incluindo hash de senhas com Argon2, uso de JWT com expiração e verificações iniciais de identidade, empresa e autorização. A presença desses mecanismos não comprova cobertura completa nem elimina a necessidade de revisão.

Pontos que exigem validação ou evolução:
- revogação efetiva de credenciais de acesso e gerenciamento de sessões;
- MFA e recuperação segura de conta;
- limitação de tentativas e proteção contra automação abusiva;
- revisão sistemática de autorização em todas as rotas;
- cobertura de isolamento em listagens, relatórios e tarefas;
- auditoria, retenção e proteção dos registros;
- testes com PostgreSQL e cenários concorrentes;
- gestão de segredos e endurecimento de implantação;
- análise de dependências e imagens;
- revisão independente e testes de penetração autorizados.

O comportamento de encerramento de sessão e de credenciais de acesso deve ser conferido no código e nos testes da versão utilizada. Não presuma que descartar um token no navegador revogue uma credencial já emitida no servidor.

## 12. Segurança nas contribuições

Pull requests que alterem áreas sensíveis devem explicar:
- quais ativos e dados são afetados;
- quais permissões são necessárias;
- como o escopo empresarial é aplicado;
- quais cenários negativos foram testados;
- se há mudança de configuração ou migração;
- como a alteração será monitorada;
- quais limitações permanecem.

Consulte também [Como contribuir](CONTRIBUTING.md), [Revisão de segurança](documentacao/REVISAO-DE-SEGURANCA.md) e [Resposta a incidentes](documentacao/RESPOSTA-A-INCIDENTES.md).

## 13. Incidentes e resposta

Em caso de suspeita de incidente em uma instância:
1. preserve evidências sem ampliar o acesso aos dados;
2. identifique sistemas e contas potencialmente afetados;
3. contenha o acesso comprometido de forma controlada;
4. preserve logs relevantes;
5. rotacione credenciais expostas;
6. avalie integridade de dados e serviços;
7. restaure a operação somente após validação;
8. documente causa, impacto e ações preventivas.

A resposta deve ser conduzida pelo responsável pelo ambiente, considerando obrigações legais, contratuais e de comunicação aplicáveis.

## 14. Atualizações desta política

Mudanças relevantes nesta política devem ser registradas no histórico do repositório. Consulte o histórico Git para identificar a versão e o commit correspondentes.

---

**Repositório:** https://github.com/WendellSantoss/cs-erp  
**Canal de relato:** Avisos de Segurança do GitHub / comunicação privada, se habilitada  
**Idioma:** Português
