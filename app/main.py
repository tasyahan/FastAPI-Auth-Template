from fastapi import FastAPI
from app.routes.base import router as base_router
from app.routes.auth import router as auth_router

app = FastAPI(
    title="FastAPI Auth Template",
    description="Authentication REST API template using FastAPI, MySQL, JWT, SQLAlchemy, Alembic, dan JWT",
    version="1.0.0"
)

app.include_router(base_router)
app.include_router(auth_router)