from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends

from config import ALGORITHM, SECRET_KEY
from services.token import TokenService


async def get_token_service() -> AsyncGenerator[TokenService]:
    yield TokenService(secret_key=SECRET_KEY, algorithm=ALGORITHM)


TokenServiceDep = Annotated[TokenService, Depends(get_token_service, scope="lifespan")]
