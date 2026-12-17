# Installation and Execution

## Prerequisites

Python 3.12, Node.js 22, Git, and Docker Compose (for PostgreSQL).

## Configuration

Copy `.env.example` to `.env`. Set the database password and generate a random key for `SECRET_KEY`. Do not reuse the example key in shared or production environments.

## Database

```bash
docker compose up -d database
```

## Backend

From the repository root:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
alembic -c backend/alembic.ini upgrade head
```

Create the first company and administrator (the password is requested interactively):

```bash
python -m scripts.create_administrator --name "Company" --slug company --administrator "Administrator" --email admin@company.com
```

Start the API:

```bash
uvicorn app.main:app --app-dir backend --reload
```

API: http://localhost:8000  
OpenAPI: http://localhost:8000/docs

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Interface: http://localhost:5173  
By default, the frontend uses http://localhost:8000/api/v1. To change this, set `VITE_API_URL` before starting Vite.

## Tests

```bash
pytest
cd frontend
npm test
npm run build
```

## Notes

The local environment uses an access token stored in the browser session. Logout removes the token from the client, but server-side revocation is not yet available. Do not treat this version as production-ready.
