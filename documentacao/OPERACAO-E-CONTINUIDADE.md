# operação, observabilidade e continuidade de serviço

## 1. finalidade

definir práticas para execução, monitoramento, diagnóstico, cópia de segurança, restauração, gestão de mudanças e continuidade. este documento descreve procedimentos de referência e não comprova infraestrutura de produção implantada.

## 2. ambientes

| ambiente | finalidade | dados permitidos |
|---|---|---|
| desenvolvimento | implementação local | dados sintéticos |
| teste | verificação automatizada | fixtures isoladas |
| homologação | validação integrada | dados sintéticos ou anonimizados |
| produção | operação empresarial | dados reais sob controles aplicáveis |

manter credenciais independentes. não promover dumps de produção para ambientes inferiores sem anonimização aprovada.

## 3. inicialização e configuração

a configuração deve ser validada no startup. variáveis obrigatórias, como conexão de banco e segredo de assinatura, devem possuir formato e política de ambiente documentados. valores de desenvolvimento não podem ser aceitos silenciosamente em produção.

procedimento: provisionar dependências e rede; injetar segredos; validar conectividade; aplicar migrações compatíveis; iniciar aplicação; verificar liveness e readiness; executar smoke tests; liberar tráfego conforme capacidade.

## 4. saúde e prontidão

verificação de atividade responde se o processo está ativo. verificação de prontidão verifica se dependências essenciais permitem atender requisições. o cs-erp documenta get /api/v1/health e get /api/v1/ready, sendo este último associado à conectividade com o banco.

falha de readiness não deve ser mascarada como sucesso. o orquestrador, proxy ou operador deve impedir tráfego a uma instância incapaz de operar.

## 5. observabilidade

### logs
logs devem ser estruturados, com timestamp, nível, serviço, ambiente, identificador de correlação e evento. não incluir senha, token, segredo, payload pessoal integral ou dados financeiros desnecessários.

níveis: debug para diagnóstico local; info para eventos esperados; warning para condição anormal recuperável; error para falha de operação; critical para indisponibilidade ou risco sistêmico.

### métricas
indicadores candidatos: taxa de requisições, distribuição de latência, respostas 4xx/5xx, disponibilidade, conexões e latência do banco, cpu, memória, armazenamento, falhas de autenticação, migrações e reinicializações.

metas e limiares devem derivar de linha de base e impacto de negócio, não de números arbitrários.

### rastreamento
quando a complexidade justificar, adotar identificadores de correlação entre interface, api e dependências. não propagar dados pessoais ou credenciais como atributos. em monólito, logs e métricas estruturados podem ser suficientes inicialmente.

## 6. gestão de incidentes

um incidente deve possuir identificador, início, detecção, impacto, serviços afetados, responsável, ações, comunicações, causa provável e encerramento. prioridade considera impacto, abrangência, sensibilidade dos dados e duração.

fluxo: detectar; classificar; designar responsável; conter; diagnosticar; restaurar; validar integridade; comunicar; e realizar revisão pós-incidente. a revisão deve identificar causas sistêmicas e ações preventivas.

## 7. cópia de segurança

a política deve especificar escopo, modalidade e frequência; retenção e rotação; criptografia; controle de acesso; localização; monitoramento; responsáveis; e procedimento de restauração.

cópia de segurança não é válido apenas por ter sido gerado. deve ser restaurável em ambiente isolado e ter consistência verificada.

## 8. rpo e rto

rpo define perda máxima de dados temporalmente aceitável; rto define tempo-alvo para restabelecer serviço. ambos dependem de criticidade, custo e capacidade operacional. devem ser aprovados pelos responsáveis e exercitados em simulações.

## 9. restauração

selecionar ponto aprovado; provisionar ambiente isolado; restaurar banco e artefatos; verificar esquema e integridade referencial; executar smoke tests e consultas críticas; comparar consistência; registrar duração e limitações; liberar conforme plano de retorno. não sobrescrever produção durante teste.

## 10. mudanças e publicação

toda mudança deve possuir registro de alteração rastreável, revisão, resultado de integração contínua e plano de reversão. mudanças de esquema incompatíveis exigem implantação em etapas. interromper publicação diante de falha em migração, teste crítico ou verificação de integridade.

## 11. capacidade e checklist

medir cenários representativos de usuários, volume e concorrência. avaliar pool de conexões, consultas lentas, índices, memória, limites de payload e exportações. não estabelecer garantias sem teste reproduzível.

- [ ] configuração validada.
- [ ] segredos injetados por canal protegido.
- [ ] banco com privilégio mínimo.
- [ ] migrações verificadas.
- [ ] verificação de atividade e readiness operacionais.
- [ ] logs sem dados sensíveis.
- [ ] métricas e alertas essenciais.
- [ ] cópia de segurança recente e íntegro.
- [ ] restauração testada.
- [ ] plano de incidente disponível.
- [ ] pacote rastreável ao commit.
- [ ] plano de reversão documentado.
