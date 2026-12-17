# guia de testes

## backend

na raiz do repositório, crie e ative um ambiente virtual e instale as dependências de desenvolvimento:

    python -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    pytest

no windows powershell, a ativação pode ser feita com:

    .venv\scripts\activate.ps1

## qualidade estática

execute o ruff para verificar problemas de estilo e erros comuns:

    ruff check backend

## frontend

entre na pasta `frontend`, instale as dependências conforme o gerenciador adotado pelo projeto e execute os scripts disponíveis em `package.json`:

    npm install
    npm run

use os scripts de teste e compilação definidos pelo próprio projeto. não presuma que uma execução foi aprovada sem consultar seu resultado.

## critérios para uma alteração

- incluir teste para comportamento novo ou corrigido.
- cobrir cenários válidos, inválidos e de autorização quando aplicável.
- evitar dependência de serviços externos em testes unitários.
- isolar dados de teste e limpar overrides de dependências após cada caso.
- executar a suíte relevante antes de solicitar revisão.

registre no pull request os comandos executados e seus resultados reais.
