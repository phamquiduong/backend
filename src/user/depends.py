from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends

from common.dependencies import PasswordServiceDep, SessionDep
from user.services import UserService


async def get_user_service(session: SessionDep, password_service: PasswordServiceDep) -> AsyncGenerator[UserService]:
    yield UserService(
        session=session,
        password_service=password_service,
    )


UserServiceDep = Annotated[UserService, Depends(get_user_service)]
