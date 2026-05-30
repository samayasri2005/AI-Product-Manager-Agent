from uuid import UUID

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Response
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import AsyncSessionLocal, get_session
from app.models.startup import ProjectCreate, ProjectRead
from app.services.export_service import export_json, export_markdown, export_pdf
from app.services.project_service import create_project, get_project, run_project_generation, to_project_read

router = APIRouter(prefix="/projects", tags=["projects"])


@router.post("", response_model=ProjectRead, status_code=201)
async def create_startup_project(
    payload: ProjectCreate,
    background_tasks: BackgroundTasks,
    session: AsyncSession = Depends(get_session),
) -> ProjectRead:
    project = await create_project(session, payload.idea)
    background_tasks.add_task(run_project_generation, AsyncSessionLocal, project.id)
    return to_project_read(project)


@router.get("/{project_id}", response_model=ProjectRead)
async def read_startup_project(project_id: UUID, session: AsyncSession = Depends(get_session)) -> ProjectRead:
    project = await get_project(session, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    return to_project_read(project)


@router.get("/{project_id}/export/{format}")
async def export_startup_project(project_id: UUID, format: str, session: AsyncSession = Depends(get_session)) -> Response:
    project = await get_project(session, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail="Project not found")
    if project.result is None:
        raise HTTPException(status_code=409, detail="Project generation is not complete")

    if format == "json":
        return Response(export_json(project.result), media_type="application/json")
    if format == "markdown":
        return Response(
            export_markdown(project.result),
            media_type="text/markdown",
            headers={"Content-Disposition": f'attachment; filename="{project_id}.md"'},
        )
    if format == "pdf":
        return Response(
            export_pdf(project.result),
            media_type="application/pdf",
            headers={"Content-Disposition": f'attachment; filename="{project_id}.pdf"'},
        )
    raise HTTPException(status_code=400, detail="Unsupported export format")
