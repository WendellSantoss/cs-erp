# Instalação e execução

## Pré-requisitos
Python 3.12, Node.js 22, Git e Docker Compose (opcional, para PostgreSQL).

## Configuração
Copie `.env.example` para `.env` e configure uma senha local para o PostgreSQL.

## Banco de dados
```bash
docker compose up -d banco
```

## Backend
Na raiz do repositório:
```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\\Scripts\\Activate.ps1
pip install -e ".[dev]"
alembic -c backend/alembic.ini upgrade head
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

## Testes
```bash
pytest
cd frontend
npm test
npm run build
```
