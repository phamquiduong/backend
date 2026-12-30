from typing import Annotated

from fastapi import Depends

from config import ALGORITHM, SECRET_KEY
from services.jwt_token import JWTService


async def get_jwt_service() -> JWTService:
    return JWTService(secret_key=SECRET_KEY, algorithm=ALGORITHM)


JWTServiceDep = Annotated[JWTService, Depends(get_jwt_service, scope="lifespan")]
