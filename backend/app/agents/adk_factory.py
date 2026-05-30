import json

from app.agents.specs import AGENT_SPECS, AgentSpec
from app.core.config import get_settings

try:
    from google.adk import Agent
except Exception:  # pragma: no cover - keeps local development available without ADK installed
    Agent = None


def build_instruction(spec: AgentSpec) -> str:
    return (
        f"You are the {spec.display_name}. {spec.responsibility} "
        "Return only valid JSON matching this exact top-level shape: "
        f"{json.dumps(spec.output_schema)}. "
        "Use concrete, implementation-ready details. Do not include markdown."
    )


def build_adk_agents() -> dict[str, object]:
    settings = get_settings()
    if Agent is None:
        return {}
    return {
        spec.key: Agent(
            name=spec.display_name.replace(" ", "_").lower(),
            model=settings.gemini_model,
            instruction=build_instruction(spec),
        )
        for spec in AGENT_SPECS
    }
