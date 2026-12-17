# Backup and Restoration Procedure

## Purpose

Establish a minimum routine to protect CS-ERP data. The commands below are operational references and must be adapted to the deployment environment.

## PostgreSQL backup

With access to the PostgreSQL service and official tools installed, run:

```bash
pg_dump --format=custom --no-owner --file=cs-erp-$(date +%F).dump "$DATABASE_URL"
```

Store the file separately from the primary server, with restricted access and encryption at rest. Never commit backups to Git.

## Restoration

First create an isolated target database and validate PostgreSQL version compatibility. Then run:

```bash
pg_restore --clean --if-exists --no-owner --dbname="$DATABASE_URL_RESTORATION" cs-erp-backup.dump
```

The `--clean` option removes existing objects in the target and must not be used without confirming the selected database.

## Mandatory checks

- Record the date, owner, size, and backup result.
- Monitor failures and available storage.
- Test restorations periodically.
- Define recovery objectives (RPO and RTO) with business owners.
- Restrict access to files and never store passwords in terminal history or the repository.

A backup should only be considered reliable after a successful test restoration.
