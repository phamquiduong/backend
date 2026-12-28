from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends

from services.password import PasswordService


async def get_password_service() -> AsyncGenerator[PasswordService]:
    yield PasswordService()


PasswordServiceDep = Annotated[PasswordService, Depends(get_password_service, scope="lifespan")]
