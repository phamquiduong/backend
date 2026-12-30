from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends

from apps.auth.services import AuthService
from dependencies.token import TokenServiceDep


async def get_auth_service(token_service: TokenServiceDep) -> AsyncGenerator[AuthService]:
    yield AuthService(token_service)


AuthServiceDep = Annotated[AuthService, Depends(get_auth_service, scope="lifespan")]
