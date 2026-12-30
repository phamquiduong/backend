from typing import Annotated

from fastapi import Depends

from services.password import PasswordService


# Move Password Service to threading, not block asyncio thread
def get_password_service() -> PasswordService:
    return PasswordService()


PasswordServiceDep = Annotated[PasswordService, Depends(get_password_service, scope="lifespan")]
