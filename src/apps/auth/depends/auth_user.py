from typing import Annotated

from fastapi import Depends

from apps.auth.depends.auth_user_id import AuthUserIdDep
from apps.user.depends import UserServiceDep
from models.user import User


async def get_auth_user(auth_user_id: AuthUserIdDep, user_service: UserServiceDep) -> User:
    return await user_service.get_by_id(auth_user_id)


AuthUserDep = Annotated[User, Depends(get_auth_user)]
