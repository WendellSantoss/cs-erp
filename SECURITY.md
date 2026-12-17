# Política de Segurança — CS-ERP

A segurança do CS-ERP é um requisito contínuo de desenvolvimento, implantação e operação. Este documento explica como reportar vulnerabilidades, quais componentes estão no escopo, como serão tratados os relatos e quais práticas devem ser seguidas por quem executa ou contribui com o projeto.

> **Aviso de maturidade:** o CS-ERP está em desenvolvimento ativo e ainda não passou por auditoria independente. Os controles existentes são iniciais e não representam certificação, garantia de ausência de vulnerabilidades ou autorização para uso com dados empresariais reais em produção.

## 1. Como reportar uma vulnerabilidade

**Não abra uma issue pública para relatar uma vulnerabilidade explorável.** Utilize o recurso de comunicação privada de vulnerabilidades do GitHub na área Security do repositório, caso esteja habilitado.

Acesse: https://github.com/WendellSantoss/cs-erp/security

Se a comunicação privada não estiver disponível, consulte as informações de contato publicadas no perfil do mantenedor. Não publique detalhes técnicos sensíveis como alternativa.

### Informações úteis no relato
- Título curto e componente afetado.
- Versão, tag ou commit em que o problema foi observado.
- Pré-condições e configuração do ambiente.
- Impacto potencial sobre confidencialidade, integridade ou disponibilidade.
- Passos mínimos para reproduzir em ambiente próprio e autorizado.
- Evidências sanitizadas, sem credenciais ou dados pessoais.
- Sugestão de mitigação, se conhecida.

Não anexe dumps de banco, tokens ativos, senhas, documentos pessoais ou dados de clientes. Substitua valores reais por dados fictícios.

## 2. Escopo

Os relatos podem envolver:
- API backend, autenticação e autorização.
- Frontend e comunicação com a API.
- Isolamento de dados entre empresas e filiais.
- Modelos, migrações e integridade do banco.
- Imagens Docker, arquivos de implantação e workflows.
- Dependências de terceiros utilizadas diretamente pelo projeto.
- Exposição acidental de segredos ou informações sensíveis.

### Fora do escopo
- Problemas em sistemas de terceiros sem relação demonstrável com o repositório.
- Testes contra ambientes, contas ou dados de pessoas sem autorização.
- Engenharia social, phishing ou acesso físico.
- Relatos sem impacto de segurança demonstrável.
- Achados puramente teóricos sem cenário plausível.

## 3. Tratamento dos relatos

Os mantenedores devem buscar:
1. Confirmar o recebimento do relato privado.
2. Reproduzir o problema em ambiente controlado.
3. Avaliar impacto, alcance e possibilidade de exploração.
4. Definir correção ou mitigação proporcional.
5. Criar testes de regressão sem dados sensíveis.
6. Preparar versão corrigida e comunicar a resolução.
7. Divulgar detalhes técnicos somente quando isso não aumentar o risco.

Não há SLA de resposta ou prazo de correção formalmente garantido neste estágio. A urgência será avaliada conforme impacto e capacidade de resposta dos mantenedores.

## 4. Classificação de severidade

| Nível | Exemplos gerais | Tratamento esperado |
|---|---|---|
| Crítico | Comprometimento amplo de dados ou controle administrativo sem autorização | Prioridade máxima e contenção |
| Alto | Acesso indevido a dados empresariais ou ações privilegiadas | Correção prioritária e regressão |
| Médio | Exposição limitada ou quebra relevante de controle | Correção em ciclo próximo |
| Baixo | Falha de baixo impacto e condições restritas | Registro e priorização |

A classificação considera impacto, alcance, pré-condições e facilidade de exploração. Esta tabela é orientação inicial e não substitui análise técnica.

## 5. Divulgação responsável

- Dê aos mantenedores oportunidade razoável de investigar e corrigir antes de divulgar detalhes.
- Não explore o problema além do necessário para demonstrar impacto.
- Não acesse, altere, copie ou exclua dados de terceiros.
- Não degrade a disponibilidade de serviços.
- Não publique provas de conceito que exponham usuários ou facilitem abuso antes da mitigação.
- Combine previamente qualquer divulgação coordenada.

Não há programa formal de recompensa por bugs anunciado neste repositório.

## 6. Responsabilidades de quem opera o sistema

Quem implanta o CS-ERP deve:
- Gerar segredos exclusivos e fortes por ambiente.
- Não utilizar credenciais de exemplo em ambientes compartilhados ou de produção.
- Manter banco de dados e serviços administrativos em redes restritas.
- Publicar aplicações por HTTPS.
- Limitar CORS às origens necessárias.
- Conceder o menor privilégio possível a usuários e serviços.
- Atualizar dependências e imagens de forma controlada.
- Fazer backups e testar restauração periodicamente.
- Monitorar erros, acessos administrativos e disponibilidade.
- Remover dados de teste antes de utilizar bases reais.
- Definir retenção, descarte e acesso a dados pessoais conforme obrigações aplicáveis.

## 7. Requisitos para contribuições

Alterações relacionadas a segurança devem:
- Validar entradas no servidor.
- Verificar autorização em cada operação protegida.
- Respeitar o escopo de empresa e filial.
- Evitar SQL construído por concatenação de entrada externa.
- Não registrar senhas, tokens, chaves ou dados pessoais desnecessários.
- Adicionar testes para acesso permitido e negado.
- Revisar impacto sobre migrações e dados existentes.
- Documentar configurações e limitações introduzidas.

Consulte o [checklist de revisão de segurança](documentacao/REVISAO-DE-SEGURANCA.md) e o [plano de resposta a incidentes](documentacao/RESPOSTA-A-INCIDENTES.md).

## 8. Controles existentes e limitações conhecidas

O código atual contém controles iniciais, como hash de senhas com Argon2, tokens JWT com expiração, validação do usuário e da empresa em dependências autenticadas e verificações iniciais de autorização. A cobertura e a eficácia desses controles precisam ser avaliadas continuamente.

Pontos pendentes ou que exigem validação adicional:
- Revogação efetiva de tokens e gerenciamento de sessões.
- MFA e recuperação segura de conta.
- Limitação de tentativas e proteção contra abuso automatizado.
- Permissões granulares e revisão sistemática de cada rota.
- Política completa de auditoria, retenção e acesso aos registros.
- Testes de integração PostgreSQL, concorrência e isolamento.
- Gestão de segredos e endurecimento dos ambientes.
- Revisão independente de segurança e testes de penetração autorizados.

**Limitação conhecida:** o endpoint de logout atualmente não invalida tokens JWT já emitidos no servidor; o cliente deve descartar o token. Portanto, o logout atual não deve ser tratado como revogação criptográfica ou encerramento forçado de sessão.

## 9. Dados e privacidade

Não utilize dados pessoais ou empresariais reais em issues, pull requests, capturas de tela, logs de demonstração ou ambientes públicos. Utilize dados sintéticos em testes. O tratamento de dados em implantação real exige avaliação das obrigações legais e contratuais aplicáveis, incluindo a LGPD quando pertinente.

## 10. Histórico da política

Esta política acompanha a evolução do projeto. Mudanças relevantes devem ser registradas no histórico de alterações. A data e o commit desta versão podem ser consultados no histórico Git.

---
**Repositório:** https://github.com/WendellSantoss/cs-erp  
**Canal de relato:** GitHub Security Advisories / Private vulnerability reporting, se habilitado.
