from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.api import enroll, recognize, delete, update, health, list
from app.core.exception_handler import register_exception_handlers
from app.ml.model_loader import ensure_model_exists

from app.infrastructure.database import engine
from app.domain.base import Base

from app.infrastructure.eureka import register_with_eureka, stop_eureka


@asynccontextmanager
async def lifespan(app: FastAPI):
    # 🔹 Startup
    ensure_model_exists()

    # 🔹 Register with Eureka
    try:
        await register_with_eureka()
    except Exception:
        pass

    # 🔹 Create DB tables (idempotent)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    # 🔹 Shutdown
    await stop_eureka()

app = FastAPI(
    title="Face Attendance System",
    lifespan=lifespan,
)

app.include_router(enroll.router)
app.include_router(recognize.router)
app.include_router(update.router)
app.include_router(delete.router)
app.include_router(health.router)
app.include_router(list.router)

register_exception_handlers(app)
