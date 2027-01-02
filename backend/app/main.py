from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.errors import add_error_handlers
from app.api.healthy import router as health_router
from app.api.password import router as password_router
from app.api.register import router as register_router
from app.api.users import router as users_router
from app.api.venues import router as venues_router

app = FastAPI(title="EVORA API", version="1.0.0")

add_error_handlers(app)

app.include_router(health_router)
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(register_router)
app.include_router(password_router)
app.include_router(venues_router)
