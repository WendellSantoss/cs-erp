# Testing Guide

## Backend

From the repository root, create and activate a virtual environment and install development dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Static quality

Run Ruff to check style issues and common errors:

```bash
ruff check backend
```

## Frontend

Enter the `frontend` directory, install dependencies using the package manager adopted by the project, and inspect the scripts available in `package.json`:

```bash
npm install
npm run
```

Use the test and build scripts defined by the project itself. Do not assume a run passed without checking its result.

## Change criteria

- Add a test for new or corrected behavior.
- Cover valid, invalid, and authorization scenarios where applicable.
- Avoid external service dependencies in unit tests.
- Isolate test data and clean up dependency overrides after each case.
- Run the relevant suite before requesting review.

Record the commands executed and their actual results in the pull request.
