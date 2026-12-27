from fastapi import APIRouter
from sqlalchemy import text

from app.core.database import engine, redis_client

router = APIRouter(tags=["health"])


@router.get("/health")
async def health():
    result = {"db": "ok", "redis": "ok"}

    try:
        async with engine.connect() as conn:
            await conn.execute(text("SELECT 1"))
    except Exception:
        result["db"] = "error"

    try:
        await redis_client.ping()
    except Exception:
        result["redis"] = "error"

    return result
