# Operação, Observabilidade e Continuidade de Serviço

## 1. Finalidade

Definir práticas para execução, monitoramento, diagnóstico, backup, restauração, gestão de mudanças e continuidade. Este documento descreve procedimentos de referência e não comprova infraestrutura de produção implantada.

## 2. Ambientes

| Ambiente | Finalidade | Dados permitidos |
|---|---|---|
| Desenvolvimento | Implementação local | Dados sintéticos |
| Teste | Verificação automatizada | Fixtures isoladas |
| Homologação | Validação integrada | Dados sintéticos ou anonimizados |
| Produção | Operação empresarial | Dados reais sob controles aplicáveis |

Manter credenciais independentes. Não promover dumps de produção para ambientes inferiores sem anonimização aprovada.

## 3. Inicialização e configuração

A configuração deve ser validada no startup. Variáveis obrigatórias, como conexão de banco e segredo de assinatura, devem possuir formato e política de ambiente documentados. Valores de desenvolvimento não podem ser aceitos silenciosamente em produção.

Procedimento: provisionar dependências e rede; injetar segredos; validar conectividade; aplicar migrações compatíveis; iniciar aplicação; verificar liveness e readiness; executar smoke tests; liberar tráfego conforme capacidade.

## 4. Saúde e prontidão

Liveness responde se o processo está ativo. Readiness verifica se dependências essenciais permitem atender requisições. O CS-ERP documenta GET /api/v1/health e GET /api/v1/ready, sendo este último associado à conectividade com o banco.

Falha de readiness não deve ser mascarada como sucesso. O orquestrador, proxy ou operador deve impedir tráfego a uma instância incapaz de operar.

## 5. Observabilidade

### Logs
Logs devem ser estruturados, com timestamp, nível, serviço, ambiente, identificador de correlação e evento. Não incluir senha, token, segredo, payload pessoal integral ou dados financeiros desnecessários.

Níveis: DEBUG para diagnóstico local; INFO para eventos esperados; WARNING para condição anormal recuperável; ERROR para falha de operação; CRITICAL para indisponibilidade ou risco sistêmico.

### Métricas
Indicadores candidatos: taxa de requisições, distribuição de latência, respostas 4xx/5xx, disponibilidade, conexões e latência do banco, CPU, memória, armazenamento, falhas de autenticação, migrações e reinicializações.

Metas e limiares devem derivar de linha de base e impacto de negócio, não de números arbitrários.

### Rastreamento
Quando a complexidade justificar, adotar identificadores de correlação entre frontend, API e dependências. Não propagar dados pessoais ou credenciais como atributos. Em monólito, logs e métricas estruturados podem ser suficientes inicialmente.

## 6. Gestão de incidentes

Um incidente deve possuir identificador, início, detecção, impacto, serviços afetados, responsável, ações, comunicações, causa provável e encerramento. Prioridade considera impacto, abrangência, sensibilidade dos dados e duração.

Fluxo: detectar; classificar; designar responsável; conter; diagnosticar; restaurar; validar integridade; comunicar; e realizar revisão pós-incidente. A revisão deve identificar causas sistêmicas e ações preventivas.

## 7. Backup

A política deve especificar escopo, modalidade e frequência; retenção e rotação; criptografia; controle de acesso; localização; monitoramento; responsáveis; e procedimento de restauração.

Backup não é válido apenas por ter sido gerado. Deve ser restaurável em ambiente isolado e ter consistência verificada.

## 8. RPO e RTO

RPO define perda máxima de dados temporalmente aceitável; RTO define tempo-alvo para restabelecer serviço. Ambos dependem de criticidade, custo e capacidade operacional. Devem ser aprovados pelos responsáveis e exercitados em simulações.

## 9. Restauração

Selecionar ponto aprovado; provisionar ambiente isolado; restaurar banco e artefatos; verificar esquema e integridade referencial; executar smoke tests e consultas críticas; comparar consistência; registrar duração e limitações; liberar conforme plano de retorno. Não sobrescrever produção durante teste.

## 10. Mudanças e publicação

Toda mudança deve possuir commit rastreável, revisão, resultado de CI e plano de reversão. Mudanças de esquema incompatíveis exigem implantação em etapas. Interromper publicação diante de falha em migração, teste crítico ou health check.

## 11. Capacidade e checklist

Medir cenários representativos de usuários, volume e concorrência. Avaliar pool de conexões, consultas lentas, índices, memória, limites de payload e exportações. Não estabelecer garantias sem teste reproduzível.

- [ ] Configuração validada.
- [ ] Segredos injetados por canal protegido.
- [ ] Banco com privilégio mínimo.
- [ ] Migrações verificadas.
- [ ] Liveness e readiness operacionais.
- [ ] Logs sem dados sensíveis.
- [ ] Métricas e alertas essenciais.
- [ ] Backup recente e íntegro.
- [ ] Restauração testada.
- [ ] Plano de incidente disponível.
- [ ] Artefato rastreável ao commit.
- [ ] Plano de reversão documentado.
