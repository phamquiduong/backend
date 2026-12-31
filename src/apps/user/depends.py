from typing import Annotated

from fastapi import Depends

from apps.user.services import UserService
from dependencies.db import SessionDep
from dependencies.password_service import PasswordServiceDep


async def _get_user_service(session: SessionDep, password_service: PasswordServiceDep) -> UserService:
    return UserService(session, password_service)


UserServiceDep = Annotated[UserService, Depends(_get_user_service)]
