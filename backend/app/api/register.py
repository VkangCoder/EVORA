from fastapi import APIRouter, status

from app.api.deps import SessionDep
from app.core.security import create_access_token
from app.schemas.auth import (
    EmailCodeRequest,
    EmailRequest,
    RegisterRequest,
    TicketResponse,
    TokenResponse,
)
from app.services import auth_service

router = APIRouter(prefix="/auth/register", tags=["register"])


@router.post("/start", status_code=status.HTTP_204_NO_CONTENT)
async def start(data: EmailRequest, session: SessionDep):
    await auth_service.start_register(session, data.email)


@router.post("/verify", response_model=TicketResponse)
async def verify(data: EmailCodeRequest):
    return TicketResponse(
        ticket=await auth_service.verify_register(data.email, data.code)
    )


@router.post("", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def finish(data: RegisterRequest, session: SessionDep):
    user = await auth_service.finish_register(
        session, data.ticket, data.password, data.full_name
    )
    # Vừa xác thực email xong nên cho vào luôn, không hỏi mã lần nữa
    return TokenResponse(access_token=create_access_token(user.id))
