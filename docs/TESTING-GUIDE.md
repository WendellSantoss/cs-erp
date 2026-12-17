# Guia de testes

## Backend

Na raiz do repositório, crie e ative um ambiente virtual e instale as dependências de desenvolvimento:

    python -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    pytest

No Windows PowerShell, a ativação pode ser feita com:

    .venv\Scripts\Activate.ps1

## Qualidade estática

Execute o Ruff para verificar problemas de estilo e erros comuns:

    ruff check backend

## Frontend

Entre na pasta `frontend`, instale as dependências conforme o gerenciador adotado pelo projeto e execute os scripts disponíveis em `package.json`:

    npm install
    npm run

Use os scripts de teste e compilação definidos pelo próprio projeto. Não presuma que uma execução foi aprovada sem consultar seu resultado.

## Critérios para uma alteração

- Incluir teste para comportamento novo ou corrigido.
- Cobrir cenários válidos, inválidos e de autorização quando aplicável.
- Evitar dependência de serviços externos em testes unitários.
- Isolar dados de teste e limpar overrides de dependências após cada caso.
- Executar a suíte relevante antes de solicitar revisão.

Registre no pull request os comandos executados e seus resultados reais.
