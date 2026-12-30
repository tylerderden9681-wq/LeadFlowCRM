from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.routers.leads import router as leads_router
from app.database import engine, Model


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    yield


app = FastAPI(title="Мини CRM", lifespan=lifespan)
app.include_router(leads_router)
