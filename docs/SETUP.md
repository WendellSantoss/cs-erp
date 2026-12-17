# Instalação e execução

## Pré-requisitos
Python 3.12, Node.js 22, Git e Docker Compose (para PostgreSQL).

## Configuração
Copie .env.example para .env. Ajuste a senha do banco e gere uma chave aleatória para SECRET_KEY. Não reutilize a chave de exemplo em ambientes compartilhados ou de produção.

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
```

Crie a primeira empresa e seu administrador (a senha será solicitada de forma interativa):
```bash
python -m scripts.criar_administrador --nome "Empresa" --slug empresa --administrador "Administrador" --email admin@empresa.com
```

Inicie a API:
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
Por padrão, o frontend usa http://localhost:8000/api/v1. Para alterar, defina VITE_API_URL antes de iniciar o Vite.

## Testes
```bash
pytest
cd frontend
npm test
npm run build
```

## Observações
O ambiente local usa token de acesso armazenado na sessão do navegador. O logout remove o token do cliente, mas ainda não há revogação server-side. Não trate esta versão como pronta para produção.
