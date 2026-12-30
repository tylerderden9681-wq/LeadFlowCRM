from contextlib import asynccontextmanager
from fastapi import FastAPI
from routers.leads import router as leads_router

from database import engine, Model
from models import LeadModel


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
    yield


app = FastAPI(title="Мини CRM", lifespan=lifespan)
app.include_router(leads_router)
