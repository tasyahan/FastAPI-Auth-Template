from fastapi import APIRouter
from sqlalchemy import text
from app.config.database import engine
from datetime import datetime
import time
import os

router = APIRouter(tags=["Base"])


@router.get("/")
def read_root():
    return {
        "status": "success",
        "message": "API is running",
        "service": "FastAPI Backend",
        "timestamp": datetime.utcnow().isoformat()
    }


@router.get("/health")
def health_check():
    return {
        "status": "success",
        "service": "FastAPI Backend",
        "environment": os.getenv("ENV", "development"),
        "timestamp": datetime.utcnow().isoformat()
    }


@router.get("/health/db")
def test_database_connection():

    start_time = time.time()

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        response_time = round((time.time() - start_time) * 1000, 2)

        return {
            "status": "success",
            "service": "FastAPI Backend",
            "database": "connected",
            "response_time_ms": response_time,
            "timestamp": datetime.utcnow().isoformat()
        }

    except Exception as e:

        return {
            "status": "error",
            "service": "FastAPI Backend",
            "database": "disconnected",
            "error": str(e),
            "timestamp": datetime.utcnow().isoformat()
        }