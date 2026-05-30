from typing import Any

from app.models.startup import FinalReport


PROJECT_STRUCTURE = [
    "backend/app/agents - ADK agent definitions and instructions",
    "backend/app/services - orchestration, Gemini execution, exports",
    "backend/app/api - FastAPI routers",
    "backend/app/models - Pydantic contracts",
    "backend/app/db - SQLAlchemy models and sessions",
    "frontend/src/pages - React page-level views",
    "frontend/src/components - reusable UI components",
    "database/schema.sql - PostgreSQL schema",
    "docker-compose.yml - local production-like stack",
]

DEPLOYMENT_STRATEGY = [
    "Deploy FastAPI as a container on Cloud Run, ECS, or Kubernetes.",
    "Serve React static assets from CDN-backed hosting.",
    "Use managed PostgreSQL with automated backups.",
    "Store GOOGLE_API_KEY in a secret manager.",
    "Add queue workers for high-volume generation workloads.",
]


def build_final_report(idea: str, sections: dict[str, Any]) -> FinalReport:
    return FinalReport(
        idea=idea,
        market_research=sections["market_research"],
        prd=sections["prd"],
        features=sections["features"],
        architecture=sections["architecture"],
        database=sections["database"],
        apis=sections["apis"],
        ai_design=sections["ai_design"],
        security=sections["security"],
        costs=sections["costs"],
        roadmap=sections["roadmap"],
        project_structure=PROJECT_STRUCTURE,
        deployment_strategy=DEPLOYMENT_STRATEGY,
    )
