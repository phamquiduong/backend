from fastapi import APIRouter, status

from user.depends import UserServiceDep
from user.schemas import UserCreateWithPassword, UserPublic

router = APIRouter(prefix="/users", tags=["User"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def register_user_with_password(
    user_create: UserCreateWithPassword,
    user_service: UserServiceDep,
) -> UserPublic:
    user = await user_service.create_with_password(user_create)
    return UserPublic.model_validate(user.model_dump())
