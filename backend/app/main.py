from fastapi import FastAPI

from app.api.healthy import router as health_router

app = FastAPI(title="EVORA API", version="1.0.0")

app.include_router(health_router)


@app.get("/")
async def root():
    return {"message": "EVORA API"}
