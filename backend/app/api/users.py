from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import CurrentUser, SessionDep, require_role
from app.schemas.auth import UserResponse
from app.schemas.user import (
    ChangeRoleRequest,
    CreateCmsUserRequest,
    OrganizerOption,
    TemporaryPasswordResponse,
)
from app.services import user_service

router = APIRouter(
    prefix="/users", tags=["users"], dependencies=[Depends(require_role("admin"))]
)

INVALID_ORGANIZER = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="Manager và staff phải thuộc một ban tổ chức có thật, admin thì để trống",
)
NOT_CMS_USER = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Không tìm thấy tài khoản CMS này",
)


@router.get("", response_model=list[UserResponse])
async def list_users(session: SessionDep):
    return await user_service.list_users(session)


@router.get("/organizers", response_model=list[OrganizerOption])
async def list_organizers(session: SessionDep):
    return await user_service.list_organizers(session)


@router.post(
    "",
    response_model=TemporaryPasswordResponse,
    status_code=status.HTTP_201_CREATED,
)
async def create_cms_user(data: CreateCmsUserRequest, session: SessionDep):
    try:
        password = await user_service.create_cms_user(session, **data.model_dump())
    except user_service.InvalidOrganizerError as error:
        raise INVALID_ORGANIZER from error
    except user_service.DuplicateUserError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Tên đăng nhập hoặc email đã được sử dụng",
        ) from error
    return TemporaryPasswordResponse(temporary_password=password)


@router.patch("/{user_id}/role", response_model=UserResponse)
async def change_role(
    user_id: int, data: ChangeRoleRequest, session: SessionDep, admin: CurrentUser
):
    if user_id == admin.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Không thể tự đổi vai trò của chính mình",
        )
    try:
        return await user_service.change_role(
            session, user_id, data.role, data.organizer_id
        )
    except user_service.NotCmsUserError as error:
        raise NOT_CMS_USER from error
    except user_service.InvalidOrganizerError as error:
        raise INVALID_ORGANIZER from error


@router.post("/{user_id}/password", response_model=TemporaryPasswordResponse)
async def reset_password(user_id: int, session: SessionDep):
    try:
        password = await user_service.reset_password(session, user_id)
    except user_service.NotCmsUserError as error:
        raise NOT_CMS_USER from error
    return TemporaryPasswordResponse(temporary_password=password)


@router.delete("/{user_id}/totp", response_model=UserResponse)
async def reset_totp(user_id: int, session: SessionDep):
    try:
        return await user_service.reset_totp(session, user_id)
    except user_service.NotCmsUserError as error:
        raise NOT_CMS_USER from error
