import uuid
from typing import Any

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.specs import AGENT_SPECS
from app.db.models import StartupProject
from app.models.startup import AgentProgress, FinalReport
from app.services.gemini_service import GeminiAgentService
from app.services.report_builder import build_final_report


def initial_progress() -> list[dict[str, str]]:
    return [{"agent": spec.display_name, "status": "queued", "message": None} for spec in AGENT_SPECS]


async def create_project(session: AsyncSession, idea: str) -> StartupProject:
    project = StartupProject(id=uuid.uuid4(), idea=idea, status="queued", progress=initial_progress())
    session.add(project)
    await session.commit()
    await session.refresh(project)
    return project


async def get_project(session: AsyncSession, project_id: uuid.UUID) -> StartupProject | None:
    result = await session.execute(select(StartupProject).where(StartupProject.id == project_id))
    return result.scalar_one_or_none()


async def update_project(session: AsyncSession, project: StartupProject, **values: Any) -> StartupProject:
    for key, value in values.items():
        setattr(project, key, value)
    session.add(project)
    await session.commit()
    await session.refresh(project)
    return project


def mark_progress(progress: list[dict[str, Any]], agent_name: str, status: str, message: str | None = None) -> list[dict[str, Any]]:
    updated = []
    for item in progress:
        if item["agent"] == agent_name:
            updated.append({"agent": agent_name, "status": status, "message": message})
        else:
            updated.append(item)
    return updated


async def run_project_generation(session_factory, project_id: uuid.UUID) -> None:
    import asyncio
    import copy

    agent_service = GeminiAgentService()
    async with session_factory() as session:
        project = await get_project(session, project_id)
        if project is None:
            return
        await update_project(session, project, status="running")

    sections: dict[str, Any] = {}
    db_lock = asyncio.Lock()

    # Split specs into sequential and parallel stages
    # Stage 1: Sequential Core (Research, PRD, Features, Architecture)
    sequential_keys = {"market_research", "prd", "features", "architecture"}
    sequential_specs = [spec for spec in AGENT_SPECS if spec.key in sequential_keys]
    parallel_specs = [spec for spec in AGENT_SPECS if spec.key not in sequential_keys]

    for spec in sequential_specs:
        async with session_factory() as session:
            project = await get_project(session, project_id)
            if project is None:
                return
            progress = mark_progress(project.progress, spec.display_name, "running", "Generating section")
            await update_project(session, project, current_agent=spec.display_name, progress=progress)

        try:
            sections[spec.key] = await agent_service.run_agent(spec, project.idea, sections)
        except Exception as exc:
            async with session_factory() as session:
                project = await get_project(session, project_id)
                if project:
                    progress = mark_progress(project.progress, spec.display_name, "failed", str(exc))
                    await update_project(session, project, status="failed", error=str(exc), progress=progress)
            return

        async with session_factory() as session:
            project = await get_project(session, project_id)
            if project is None:
                return
            progress = mark_progress(project.progress, spec.display_name, "completed", "Completed")
            
            current_result = copy.deepcopy(project.result) if project.result else {"idea": project.idea}
            current_result[spec.key] = sections[spec.key]
            
            await update_project(session, project, progress=progress, result=current_result)

    # Stage 2: Parallel Independent (Database, APIs, AI, Security, Costs, Roadmap)
    async def run_parallel_agent(spec):
        async with db_lock:
            async with session_factory() as session:
                project = await get_project(session, project_id)
                if project is None or project.status == "failed":
                    return
                progress = mark_progress(project.progress, spec.display_name, "running", "Generating section")
                await update_project(session, project, current_agent="Parallel Agents", progress=progress)

        try:
            res = await agent_service.run_agent(spec, project.idea, sections)
            sections[spec.key] = res
        except Exception as exc:
            async with db_lock:
                async with session_factory() as session:
                    project = await get_project(session, project_id)
                    if project and project.status != "failed":
                        progress = mark_progress(project.progress, spec.display_name, "failed", str(exc))
                        await update_project(session, project, status="failed", error=str(exc), progress=progress)
            raise exc

        async with db_lock:
            async with session_factory() as session:
                project = await get_project(session, project_id)
                if project is None or project.status == "failed":
                    return
                progress = mark_progress(project.progress, spec.display_name, "completed", "Completed")
                current_result = copy.deepcopy(project.result) if project.result else {"idea": project.idea}
                current_result[spec.key] = res
                await update_project(session, project, progress=progress, result=current_result)

    try:
        await asyncio.gather(*(run_parallel_agent(spec) for spec in parallel_specs))
    except Exception:
        # One of the parallel agents failed, status already updated
        return

    # Finalize report
    final_report = build_final_report(project.idea, sections)
    async with session_factory() as session:
        project = await get_project(session, project_id)
        if project and project.status != "failed":
            await update_project(
                session,
                project,
                status="completed",
                current_agent=None,
                result=final_report.model_dump(mode="json", by_alias=True),
            )



def to_project_read(project: StartupProject):
    from app.models.startup import ProjectRead

    progress = [AgentProgress.model_validate(item) for item in project.progress]
    return ProjectRead(
        id=project.id,
        idea=project.idea,
        status=project.status,
        current_agent=project.current_agent,
        progress=progress,
        result=project.result,
        error=project.error,
    )
