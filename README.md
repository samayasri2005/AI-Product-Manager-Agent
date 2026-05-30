# AI Startup Builder Agent

Production-ready multi-agent startup planning application built with Google ADK, Gemini, FastAPI, React, PostgreSQL, and Docker.

## What It Generates

- Market research
- PRD
- User stories and acceptance criteria
- Feature prioritization
- System architecture
- Database design
- API design
- AI architecture
- Security considerations
- Cost estimation
- Development roadmap
- Folder structure
- Deployment strategy

## Architecture

```text
frontend/react -> fastapi api -> orchestrator -> specialized ADK/Gemini agents
                              -> postgres
                              -> export service
```

The orchestrator runs agents sequentially and passes structured JSON context between each stage.

## Quick Start

```bash
cp .env.example .env
docker compose up --build
```

Open:

- Frontend: http://localhost:5173
- Backend API: http://localhost:8000/docs

## Local Development

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

## Environment Variables

See `.env.example`.

`GOOGLE_API_KEY` enables Gemini-backed ADK execution. Without it, the app uses deterministic local generation so the UI and APIs remain testable.

## API

- `POST /api/projects` creates a generation job.
- `GET /api/projects/{project_id}` returns status and result.
- `GET /api/projects/{project_id}/export/{format}` exports `json`, `markdown`, or `pdf`.

## Deployment

See [docs/deployment.md](docs/deployment.md).
