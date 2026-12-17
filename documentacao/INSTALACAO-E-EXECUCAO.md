# instalação e execução

## pré-requisitos
python 3.12, node.js 22, git e docker compose (para postgresql).

## configuração
copie .env.example para .env. ajuste a senha do banco e gere uma chave aleatória para secret_key. não reutilize a chave de exemplo em ambientes compartilhados ou de produção.

## banco de dados
```bash
docker compose up -d banco
```

## backend
na raiz do repositório:
```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\\Scripts\\Activate.ps1
pip install -e ".[dev]"
alembic -c backend/alembic.ini upgrade head
```

crie a primeira empresa e seu administrador (a senha será solicitada de forma interativa):
```bash
python -m scripts.criar_administrador --nome "Empresa" --slug empresa --administrador "Administrador" --email admin@empresa.com
```

inicie a api:
```bash
uvicorn app.main:app --app-dir backend --reload
```
api: http://localhost:8000  
openapi: http://localhost:8000/docs

## frontend
```bash
cd frontend
npm install
npm run dev
```
interface: http://localhost:5173  
por padrão, o frontend usa http://localhost:8000/api/v1. para alterar, defina vite_api_url antes de iniciar o vite.

## testes
```bash
pytest
cd frontend
npm test
npm run build
```

## observações
o ambiente local usa token de acesso armazenado na sessão do navegador. o logout remove o token do cliente, mas ainda não há revogação server-side. não trate esta versão como pronta para produção.
