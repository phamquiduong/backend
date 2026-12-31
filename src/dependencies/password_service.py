from typing import Annotated

from fastapi import Depends

from services.password import PasswordService


# Set Password Service to threading, not block asyncio thread
def _get_password_service() -> PasswordService:
    return PasswordService()


PasswordServiceDep = Annotated[PasswordService, Depends(_get_password_service, scope="lifespan")]
