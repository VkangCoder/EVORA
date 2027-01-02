from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.concurrency import run_in_threadpool
from fastapi.security import OAuth2PasswordRequestForm

from app.api.deps import CurrentUser, SessionDep
from app.core import google
from app.schemas.auth import (
    GoogleLoginRequest,
    NewPasswordRequest,
    NextStepResponse,
    TicketRequest,
    TokenResponse,
    TotpSetupResponse,
    UserResponse,
    VerifyLoginRequest,
)
from app.services import auth_service, login_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse | NextStepResponse)
async def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep
):
    # Chuẩn OAuth2 đặt tên ô là "username", ô này nhận cả email
    user = await auth_service.authenticate(session, form.username, form.password)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sai tài khoản hoặc mật khẩu",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return await login_service.start_login(user)


@router.post("/google", response_model=TokenResponse | NextStepResponse)
async def login_with_google(data: GoogleLoginRequest, session: SessionDep):
    # Thư viện của Google chạy kiểu đồng bộ, đưa sang luồng riêng
    account = await run_in_threadpool(google.verify_credential, data.credential)
    return await login_service.start_google_login(session, account)


@router.post("/totp/setup", response_model=TotpSetupResponse)
async def setup_totp(data: TicketRequest, session: SessionDep):
    return await login_service.setup_totp(session, data.ticket)


@router.post("/login/verify", response_model=TokenResponse | NextStepResponse)
async def verify_login(data: VerifyLoginRequest, session: SessionDep):
    return await login_service.finish_login(session, data.ticket, data.code)


@router.post("/login/new-password", response_model=TokenResponse)
async def set_new_password(data: NewPasswordRequest, session: SessionDep):
    return await login_service.set_new_password(session, data.ticket, data.new_password)


@router.get("/me", response_model=UserResponse)
async def me(user: CurrentUser):
    return user
