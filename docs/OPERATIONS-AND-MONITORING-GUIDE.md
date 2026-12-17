# Operação e monitoramento

## Verificações de saúde

A API disponibiliza dois endpoints distintos:

- `GET /api/v1/health`: confirma que o processo HTTP está respondendo.
- `GET /api/v1/ready`: executa `SELECT 1` e confirma que o banco está acessível.

Use `/health` como verificação de vida do processo e `/ready` como verificação de prontidão para receber tráfego. Uma resposta `503` em `/ready` indica indisponibilidade da dependência de banco.

## Sinais que devem ser acompanhados

- Disponibilidade e latência dos endpoints.
- Taxa de respostas HTTP 4xx e 5xx.
- Tempo de resposta das consultas ao banco.
- Uso de CPU, memória e espaço em disco.
- Falhas de migração e reinicializações dos contêineres.

## Procedimento inicial de diagnóstico

1. Consultar `/api/v1/health`.
2. Consultar `/api/v1/ready`.
3. Verificar os logs da API e do banco.
4. Conferir `DATABASE_URL` e conectividade entre os serviços.
5. Confirmar se as migrações foram aplicadas.
6. Registrar horário, impacto, erro observado e ação executada.

Não exponha segredos, tokens ou dados pessoais em logs ou relatórios de incidentes.
