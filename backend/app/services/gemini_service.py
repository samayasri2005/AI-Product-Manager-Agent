import json
import os
from typing import Any

from google import genai
from google.genai import types

from app.agents.adk_factory import build_instruction
from app.agents.specs import AgentSpec
from app.core.config import get_settings
from app.services.local_generator import generate_local_output


class GeminiAgentService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.client = genai.Client(api_key=self.settings.google_api_key) if self.settings.google_api_key else None
        if self.settings.google_api_key:
            os.environ.setdefault("GOOGLE_API_KEY", self.settings.google_api_key)

    async def run_agent(self, spec: AgentSpec, idea: str, context: dict[str, Any]) -> dict[str, Any]:
        if self.client is None:
            return generate_local_output(spec.key, idea, context)

        prompt = {
            "startup_idea": idea,
            "previous_agent_outputs": context,
            "required_output": spec.output_schema,
        }
        response = await self.client.aio.models.generate_content(
            model=self.settings.gemini_model,
            contents=json.dumps(prompt),
            config=types.GenerateContentConfig(
                system_instruction=build_instruction(spec),
                response_mime_type="application/json",
                temperature=0.35,
            ),
        )
        return json.loads(response.text or "{}")
