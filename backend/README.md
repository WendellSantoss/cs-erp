# Application Service

API developed with FastAPI and organized as a modular monolith.

## Internal organization

- `api/`: HTTP routes and contracts.
- `core/`: shared configuration and security mechanisms.
- `db/`: database connection and session management.
- `modules/`: business modules separated by responsibility.
- `shared/`: components reusable across modules.

## Installation and execution

Run the commands from the repository root:

```bash
pip install -e ".[dev]"
uvicorn app.main:app --app-dir backend --reload
```

## Tests

```bash
pytest
```

Also see `docs/INSTALLATION-AND-EXECUTION.md` for complete environment setup.
