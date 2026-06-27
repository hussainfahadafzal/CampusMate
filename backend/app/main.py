from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings

# TODO: Remove create_all once Alembic migrations are wired up (Day 3).
from app.database import Base, engine
import app.models  # noqa: F401 — registers all models with Base before create_all
Base.metadata.create_all(bind=engine)

from app.routers import auth as auth_router

settings = get_settings()

app = FastAPI(
    title="CampusMate API",
    description="AI-powered multilingual student-query assistant for Indian colleges.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router.router)


@app.get("/health", tags=["meta"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}
