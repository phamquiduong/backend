from typing import Annotated

from fastapi import Depends, status

from apps.auth.consts.bearer_header import BEARER_HEADER
from apps.auth.depends.auth_user_id import AuthUserIdDep
from apps.user.depends import UserServiceDep
from errors.api_exc import APIExc
from models.user import User


async def _get_auth_user(auth_user_id: AuthUserIdDep, user_service: UserServiceDep) -> User:
    user = await user_service.get_by_id(auth_user_id)

    if not user:
        raise APIExc(status=status.HTTP_401_UNAUTHORIZED, msg="User not found", headers=BEARER_HEADER)

    return user


AuthUserDep = Annotated[User, Depends(_get_auth_user)]
