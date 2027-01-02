"""Khách quên hoặc đổi mật khẩu: nhận mã qua email rồi đặt mật khẩu mới."""

from fastapi import APIRouter, status

from app.api.deps import SessionDep
from app.schemas.auth import EmailRequest, ResetPasswordRequest
from app.services import auth_service

router = APIRouter(prefix="/auth/password", tags=["password"])


@router.post("/code", status_code=status.HTTP_204_NO_CONTENT)
async def send_code(data: EmailRequest, session: SessionDep):
    await auth_service.send_password_code(session, data.email)


@router.post("/reset", status_code=status.HTTP_204_NO_CONTENT)
async def reset(data: ResetPasswordRequest, session: SessionDep):
    await auth_service.reset_password(session, data.email, data.code, data.new_password)
