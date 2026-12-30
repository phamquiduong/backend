from typing import Annotated

from fastapi import Depends

from apps.auth.services import TokenService
from dependencies.jwt_service import JWTServiceDep


async def get_token_service(jwt_service: JWTServiceDep) -> TokenService:
    return TokenService(jwt_service)


TokenServiceDep = Annotated[TokenService, Depends(get_token_service, scope="lifespan")]
