from uuid import UUID

from fastapi import APIRouter, status

from apps.auth.depends.auth_user import AuthUserDep
from apps.user.depends import UserServiceDep
from apps.user.schemas.create import UserCreateWithPassword
from apps.user.schemas.list import GetListUserDep, ListUserResponse
from apps.user.schemas.public import UserPublic

router = APIRouter(prefix="/users", tags=["User"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def register_user_with_password(user_create: UserCreateWithPassword, user_service: UserServiceDep) -> UserPublic:
    user = await user_service.create_with_password(user_create)
    return UserPublic.model_validate(user.model_dump())


@router.get("")
async def get_list_users(get_list_user: GetListUserDep, user_service: UserServiceDep) -> ListUserResponse:
    users = await user_service.get_list(get_list_user)
    total = await user_service.count()

    return ListUserResponse(
        data=[UserPublic.model_validate(user.model_dump()) for user in users],
        page_size=get_list_user.page_size,
        page_number=get_list_user.page_number,
        total_items=total,
    )


@router.get("/me")
async def get_auth_user(auth_user: AuthUserDep) -> UserPublic:
    return UserPublic.model_validate(auth_user.model_dump())


@router.get("/{user_id}")
async def get_user_by_id(user_id: UUID, user_service: UserServiceDep) -> UserPublic:
    user = await user_service.get_by_id(user_id)
    return UserPublic.model_validate(user.model_dump())
