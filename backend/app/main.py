from fastapi import FastAPI
from sqlalchemy import text

from app.db import engine, redis_client

app = FastAPI(title="EVORA API", version="1.0.0")


@app.get("/")
async def root():
    return {"message": "EVORA API"}


@app.get("/health")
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
