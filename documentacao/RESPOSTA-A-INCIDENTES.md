# plano de resposta a incidentes de segurança

## objetivo

orientar a resposta inicial a incidentes que afetem confidencialidade, integridade ou disponibilidade do cs-erp. o procedimento deve ser adaptado à infraestrutura e às responsabilidades de cada implantação e não substitui obrigações legais ou avaliação especializada.

## 1. preparação
- definir responsáveis técnicos e substitutos.
- manter inventário de aplicações, bancos, integrações e ambientes.
- proteger acessos administrativos com menor privilégio.
- manter backups isolados e testar restauração.
- definir canal privado de comunicação e contatos de escalonamento.

## 2. identificação e registro
- registrar horário de detecção e ambiente afetado.
- preservar logs e evidências originais com acesso restrito.
- registrar sintomas, serviços envolvidos e impacto observado.
- não inserir segredos ou dados pessoais em tickets comuns.
- não apagar evidências nem reiniciar serviços sem avaliar o impacto na investigação.

## 3. classificação
avaliar alcance, duração, possibilidade de exploração, dados afetados e impacto operacional. classificar a gravidade e indicar um responsável pelo acompanhamento.

## 4. contenção
- restringir credenciais ou integrações comprometidas.
- isolar componentes afetados quando necessário.
- bloquear acessos indevidos sem destruir evidências.
- avaliar a suspensão temporária de funcionalidades.
- não executar ações destrutivas sem confirmar escopo e autorização.

## 5. erradicação e recuperação
- corrigir a causa raiz e revisar configurações relacionadas.
- rotacionar segredos potencialmente expostos.
- restaurar dados somente de cópia de segurança validada.
- aplicar migrações e atualizações de forma controlada.
- executar testes de regressão, autorização e integridade.
- monitorar o ambiente após a retomada.

## 6. comunicação
comunicar fatos confirmados, impacto conhecido, medidas tomadas e próximos passos. evitar especulação. avaliar com responsáveis legais e de privacidade eventuais obrigações de comunicação a titulares ou autoridades.

## 7. pós-incidente
- elaborar linha do tempo.
- documentar causa raiz e fatores contribuintes.
- registrar ações corretivas com responsáveis.
- criar testes que impeçam recorrência.
- atualizar procedimentos operacionais.

## registro mínimo

| campo | informação |
|---|---|
| identificador | código interno do incidente |
| detectado em | data e hora com fuso |
| ambiente | desenvolvimento, homologação ou produção |
| serviços afetados | componentes envolvidos |
| severidade | crítica, alta, média ou baixa |
| responsável | pessoa designada |
| impacto confirmado | fatos verificados |
| contenção | ações e horários |
| recuperação | evidências de validação |
| acompanhamento | pendências e prazos |

não realize testes intrusivos em sistemas de terceiros sem autorização. não compartilhe dumps, tokens, credenciais ou dados pessoais em canais públicos.
