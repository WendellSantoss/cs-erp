# Operations and Monitoring

## Health checks

The API provides two distinct endpoints:

- `GET /api/v1/health`: confirms that the HTTP process is responding.
- `GET /api/v1/ready`: executes `SELECT 1` and confirms that the database is reachable.

Use `/health` as the process liveness check and `/ready` as the readiness check before receiving traffic. A `503` response from `/ready` indicates that the database dependency is unavailable.

## Signals to monitor

- Endpoint availability and latency.
- HTTP 4xx and 5xx response rates.
- Database query response time.
- CPU, memory, and disk usage.
- Migration failures and container restarts.

## Initial diagnostic procedure

1. Query `/api/v1/health`.
2. Query `/api/v1/ready`.
3. Check API and database logs.
4. Verify `DATABASE_URL` and connectivity between services.
5. Confirm that migrations have been applied.
6. Record the time, impact, observed error, and action taken.

Do not expose secrets, tokens, or personal data in logs or incident reports.
