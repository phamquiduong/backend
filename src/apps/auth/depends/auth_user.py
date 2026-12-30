from typing import Annotated

from fastapi import Depends, status

from apps.auth.consts.bearer_header import BEARER_HEADER
from apps.auth.depends.auth_user_id import AuthUserIdDep
from apps.auth.error import AuthExc, ErrorCode
from apps.user.depends import UserServiceDep
from models.user import User


async def get_auth_user(auth_user_id: AuthUserIdDep, user_service: UserServiceDep) -> User:
    user = await user_service.get_by_id(auth_user_id)

    if not user:
        raise AuthExc(
            status=status.HTTP_401_UNAUTHORIZED,
            code=ErrorCode.USER_ID_NOT_FOUND,
            msg="User not found",
            headers=BEARER_HEADER,
        )

    return user


AuthUserDep = Annotated[User, Depends(get_auth_user)]
