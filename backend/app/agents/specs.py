from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class AgentSpec:
    key: str
    display_name: str
    responsibility: str
    output_schema: dict[str, Any]


AGENT_SPECS: list[AgentSpec] = [
    AgentSpec(
        key="market_research",
        display_name="Research Agent",
        responsibility="Competitor analysis, market gaps, USP suggestions, and risk analysis.",
        output_schema={"competitors": [{"name": "", "positioning": "", "gap": ""}], "opportunities": [], "risks": [], "usp": []},
    ),
    AgentSpec(
        key="prd",
        display_name="PRD Agent",
        responsibility="Product vision, personas, user stories, and acceptance criteria.",
        output_schema={"vision": "", "personas": [{"name": "", "goals": [], "pain_points": []}], "user_stories": [], "acceptance_criteria": []},
    ),
    AgentSpec(
        key="features",
        display_name="Feature Planning Agent",
        responsibility="MVP, V1, V2, and feature prioritization.",
        output_schema={"mvp": [], "v1": [], "v2": []},
    ),
    AgentSpec(
        key="architecture",
        display_name="System Architect Agent",
        responsibility="Architecture design, service breakdown, and scalability recommendations.",
        output_schema={"architecture": {}, "services": [{"name": "", "responsibility": ""}], "scalability_notes": []},
    ),
    AgentSpec(
        key="database",
        display_name="Database Agent",
        responsibility="Entity identification, relationships, and schema generation.",
        output_schema={"entities": [], "relationships": [], "schema": {}},
    ),
    AgentSpec(
        key="apis",
        display_name="API Agent",
        responsibility="REST API design, endpoint generation, and request/response examples.",
        output_schema={"endpoints": [{"method": "", "path": "", "request": {}, "response": {}}]},
    ),
    AgentSpec(
        key="ai_design",
        display_name="AI Agent",
        responsibility="AI requirement detection, AI workflows, prompts, RAG architecture, and evaluation metrics.",
        output_schema={"ai_required": True, "workflows": [], "prompts": [{"name": "", "prompt": ""}], "evaluation": []},
    ),
    AgentSpec(
        key="security",
        display_name="Security Agent",
        responsibility="Authentication, authorization, data protection, and security checklist.",
        output_schema={"security_items": []},
    ),
    AgentSpec(
        key="costs",
        display_name="Cost Estimation Agent",
        responsibility="Infrastructure, LLM, storage, and monthly cost estimate.",
        output_schema={"monthly_cost": {}, "assumptions": []},
    ),
    AgentSpec(
        key="roadmap",
        display_name="Roadmap Agent",
        responsibility="Development phases, sprint planning, and timeline generation.",
        output_schema={"sprint1": [], "sprint2": [], "sprint3": [], "milestones": []},
    ),
]

