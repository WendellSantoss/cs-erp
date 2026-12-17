# Database

PostgreSQL is the primary relational database for CS-ERP. The schema is maintained through Alembic migrations in the backend. Domains have explicit ownership of their tables and documented integrations.

The initial structure does not create business tables. This is intended to be done together with the platform module (companies, users, roles, and permissions), avoiding premature data modeling before rules are approved.
