from typing import Any


def generate_local_output(key: str, idea: str, context: dict[str, Any]) -> dict[str, Any]:
    product = idea.strip().rstrip(".")
    outputs: dict[str, dict[str, Any]] = {
        "market_research": {
            "competitors": [
                {"name": "Incumbent SaaS tools", "positioning": "Broad workflow coverage", "gap": "Weak specialization for this niche"},
                {"name": "Spreadsheet/manual workflows", "positioning": "Flexible and cheap", "gap": "High operational effort and poor automation"},
                {"name": "Point AI apps", "positioning": "Fast setup", "gap": "Limited end-to-end product depth"},
            ],
            "opportunities": [
                f"Focus deeply on the underserved workflow around {product}.",
                "Offer opinionated onboarding with templates and automated setup.",
                "Differentiate with transparent AI outputs, auditability, and exportable planning artifacts.",
            ],
            "risks": [
                "Weak input quality can produce generic recommendations.",
                "LLM costs can grow quickly without caching and output limits.",
                "Market research claims need citation-backed validation before investor use.",
            ],
            "usp": [
                "End-to-end startup planning in one guided workflow.",
                "Structured outputs ready for engineering, design, and fundraising.",
                "Agent-by-agent traceability for every generated section.",
            ],
        },
        "prd": {
            "vision": f"Create a focused product that turns '{product}' into a validated, buildable software plan.",
            "personas": [
                {"name": "Founder", "goals": ["Validate market", "Scope MVP"], "pain_points": ["Ambiguous requirements", "Slow planning"]},
                {"name": "Product Manager", "goals": ["Create PRDs", "Align engineering"], "pain_points": ["Incomplete context", "Manual synthesis"]},
            ],
            "user_stories": [
                "As a founder, I want to enter a raw idea so that I can receive a complete startup plan.",
                "As a product manager, I want structured requirements so that engineering can estimate delivery.",
                "As an engineer, I want architecture and API recommendations so that I can start implementation quickly.",
            ],
            "acceptance_criteria": [
                "Given a valid idea, the system generates all required report sections.",
                "Each section is available as structured JSON.",
                "Users can export the final report as JSON, Markdown, and PDF.",
            ],
        },
        "features": {
            "mvp": ["Idea intake", "Sequential agent execution", "Tabbed results view", "JSON and Markdown export"],
            "v1": ["PDF export", "Saved project history", "Editable report sections", "User authentication"],
            "v2": ["Citation-backed research", "Team collaboration", "Cost simulation", "Backlog export to Jira/Linear"],
        },
        "architecture": {
            "architecture": {
                "style": "Clean architecture with API, orchestration, domain models, persistence, and UI layers",
                "frontend": "React SPA served as static assets",
                "backend": "FastAPI application exposing project generation and export endpoints",
                "ai": "Google ADK agent definitions with Gemini structured JSON generation",
                "data": "PostgreSQL for project state and generated reports",
            },
            "services": [
                {"name": "api", "responsibility": "HTTP contract, validation, and export delivery"},
                {"name": "orchestrator", "responsibility": "Sequential agent workflow and context passing"},
                {"name": "agent_service", "responsibility": "Gemini/ADK execution with local fallback"},
                {"name": "database", "responsibility": "Project status, progress, and report persistence"},
            ],
            "scalability_notes": [
                "Move agent execution to queue workers for long-running workloads.",
                "Use Redis for progress fanout and result caching.",
                "Partition generated report storage if projects become large.",
            ],
        },
        "database": {
            "entities": ["User", "StartupProject", "AgentRun", "GeneratedReport", "ExportArtifact"],
            "relationships": [
                "User has many StartupProjects",
                "StartupProject has many AgentRuns",
                "StartupProject has one GeneratedReport",
                "GeneratedReport has many ExportArtifacts",
            ],
            "schema": {
                "startup_projects": {
                    "id": "uuid primary key",
                    "idea": "text not null",
                    "status": "varchar(32)",
                    "progress": "jsonb",
                    "result": "jsonb",
                    "created_at": "timestamptz",
                }
            },
        },
        "apis": {
            "endpoints": [
                {"method": "POST", "path": "/api/projects", "request": {"idea": product}, "response": {"id": "uuid", "status": "running"}},
                {"method": "GET", "path": "/api/projects/{project_id}", "response": {"status": "completed", "result": "FinalReport"}},
                {"method": "GET", "path": "/api/projects/{project_id}/export/json", "response": "application/json"},
                {"method": "GET", "path": "/api/projects/{project_id}/export/markdown", "response": "text/markdown"},
                {"method": "GET", "path": "/api/projects/{project_id}/export/pdf", "response": "application/pdf"},
            ]
        },
        "ai_design": {
            "ai_required": True,
            "workflows": [
                "Classify idea and extract domain assumptions.",
                "Run specialized agents sequentially with prior outputs as context.",
                "Validate each output against Pydantic schemas.",
                "Generate final report from normalized sections.",
            ],
            "prompts": [
                {"name": "Research Agent", "prompt": "Analyze competitors, opportunities, risks, and USP for the idea."},
                {"name": "Architect Agent", "prompt": "Design a scalable clean architecture for the generated product."},
            ],
            "evaluation": ["JSON schema validity", "Section completeness", "Specificity score", "Human review pass rate"],
        },
        "security": {
            "security_items": [
                "Add authenticated user ownership before public deployment.",
                "Rate-limit generation endpoints by user and IP.",
                "Encrypt database storage and enforce TLS.",
                "Never log API keys or full sensitive prompts.",
                "Validate export authorization for every project.",
            ]
        },
        "costs": {
            "monthly_cost": {
                "backend": "$20-$80",
                "postgres": "$25-$100",
                "redis": "$0-$30",
                "llm": "$30-$300 depending on report volume",
                "storage": "$5-$20",
                "estimated_total": "$80-$530",
            },
            "assumptions": [
                "Low to moderate beta usage.",
                "Gemini Flash-class model for most sections.",
                "No fine-tuning required.",
                "Reports stored as JSON in PostgreSQL.",
            ],
        },
        "roadmap": {
            "sprint1": ["Project scaffold", "Agent schemas", "Orchestrator", "Basic UI"],
            "sprint2": ["Persistence", "Exports", "Progress states", "Docker setup"],
            "sprint3": ["Auth", "Background workers", "Report editing", "Production observability"],
            "milestones": ["MVP demo", "Private beta", "Authenticated launch", "Team collaboration release"],
        },
    }
    return outputs[key]
