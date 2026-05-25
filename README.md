# AgentOS

AgentOS is a multi-agent desktop automation project.

## Monorepo Structure
- `backend/` FastAPI + agents + tools + MySQL integration
- `frontend/` React dashboard and chat UI
- `infra/` infra assets (SQL init, n8n, docker in later phases)
- `docs/` project docs and architecture

## Phase 0 Setup

## Prerequisites
- Python 3.11+
- Node.js 20+
- MySQL 8+

## Backend Setup
```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Health check:
- `http://127.0.0.1:8000/health`

## Frontend Setup
```powershell
cd frontend
npm install
copy .env.example .env
npm run dev
```

Frontend runs at:
- `http://127.0.0.1:5173`

## Lint/Format Standards

## Python (`backend/`)
```powershell
black .
isort .
flake8 .
```

## Frontend (`frontend/`)
```powershell
npm run lint
```

Prettier config is available in `frontend/.prettierrc`.

## Git Branch Strategy
See: `docs/branch_strategy.md`

- `main` stable
- `dev` integration
- `feature/*` for implementation

## Current Status
Phase 0 completed:
- Monorepo skeleton
- Backend starter app
- Frontend React scaffold
- Env templates
- Lint/format configs
- Setup documentation
