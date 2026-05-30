import asyncio
import httpx

async def main():
    async with httpx.AsyncClient() as client:
        # We need to find the latest project id first
        # We can just fetch it from the database or run a local request if we know the ID.
        # Let's import get_settings and get the latest ID from the DB
        from sqlalchemy import select
        from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
        from app.db.models import StartupProject
        from app.core.config import get_settings
        
        settings = get_settings()
        engine = create_async_engine(settings.database_url)
        AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)
        
        async with AsyncSessionLocal() as session:
            db_res = await session.execute(
                select(StartupProject).order_by(StartupProject.created_at.desc()).limit(1)
            )
            project = db_res.scalar_one_or_none()
            if not project:
                print("No project found.")
                return
            project_id = str(project.id)
            
        await engine.dispose()
        
        print(f"Querying project {project_id} from API...")
        response = await client.get(f"http://localhost:8000/api/projects/{project_id}")
        print("Status code:", response.status_code)
        if response.status_code == 200:
            data = response.json()
            print("Project Status:", data.get("status"))
            print("Current Agent:", data.get("current_agent"))
            print("Progress status of first agent:", data.get("progress")[0])
            print("Result is None?", data.get("result") is None)
            if data.get("result"):
                print("Result keys:", list(data.get("result").keys()))
        else:
            print("Error response:", response.text)

if __name__ == "__main__":
    asyncio.run(main())
