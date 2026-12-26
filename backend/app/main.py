from fastapi import FastAPI

app = FastAPI(title="Event Ticketing & Management Platform", version="1.0.0")


@app.get("/")
async def root():
    return {"message": "Event Ticketing API"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
