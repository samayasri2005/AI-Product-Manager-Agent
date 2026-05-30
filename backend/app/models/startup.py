from typing import Any, Literal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ProjectCreate(BaseModel):
    idea: str = Field(min_length=8, max_length=4000)


class AgentProgress(BaseModel):
    agent: str
    status: Literal["queued", "running", "completed", "failed"]
    message: str | None = None


class ResearchOutput(BaseModel):
    competitors: list[dict[str, Any]]
    opportunities: list[Any]
    risks: list[Any]
    usp: list[Any]


class PrdOutput(BaseModel):
    vision: str
    personas: list[dict[str, Any]]
    user_stories: list[Any]
    acceptance_criteria: list[Any]


class FeaturePlanningOutput(BaseModel):
    mvp: list[Any]
    v1: list[Any]
    v2: list[Any]


class SystemArchitectureOutput(BaseModel):
    architecture: dict[str, Any]
    services: list[dict[str, Any]]
    scalability_notes: list[Any]


class DatabaseOutput(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    entities: list[Any]
    relationships: list[Any]
    schema_: dict[str, Any] = Field(alias="schema")


class ApiOutput(BaseModel):
    endpoints: list[dict[str, Any]]


class AiOutput(BaseModel):
    ai_required: bool
    workflows: list[Any]
    prompts: list[dict[str, str]]
    evaluation: list[Any]


class SecurityOutput(BaseModel):
    security_items: list[Any]


class CostOutput(BaseModel):
    monthly_cost: dict[str, Any]
    assumptions: list[Any]


class RoadmapOutput(BaseModel):
    sprint1: list[Any]
    sprint2: list[Any]
    sprint3: list[Any]
    milestones: list[Any]



class FinalReport(BaseModel):
    idea: str
    market_research: ResearchOutput | None = None
    prd: PrdOutput | None = None
    features: FeaturePlanningOutput | None = None
    architecture: SystemArchitectureOutput | None = None
    database: DatabaseOutput | None = None
    apis: ApiOutput | None = None
    ai_design: AiOutput | None = None
    security: SecurityOutput | None = None
    costs: CostOutput | None = None
    roadmap: RoadmapOutput | None = None
    project_structure: list[str] | None = None
    deployment_strategy: list[str] | None = None


class ProjectRead(BaseModel):
    id: UUID
    idea: str
    status: str
    current_agent: str | None = None
    progress: list[AgentProgress]
    result: dict[str, Any] | None = None
    error: str | None = None

    model_config = {"from_attributes": True}

