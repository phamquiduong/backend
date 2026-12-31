from typing import Annotated

from fastapi import Depends

from apps.auth.services import TokenService
from dependencies.jwt_service import JWTServiceDep
from dependencies.redis import RedisDep


async def _get_token_service(jwt_service: JWTServiceDep, redis: RedisDep) -> TokenService:
    return TokenService(jwt_service, redis)


TokenServiceDep = Annotated[TokenService, Depends(_get_token_service, scope="lifespan")]
