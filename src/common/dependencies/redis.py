from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from redis.asyncio import Redis

from common.config import REDIS_URL


async def get_redis() -> AsyncGenerator[Redis]:
    yield Redis.from_url(REDIS_URL)


RedisDep = Annotated[Redis, Depends(get_redis, scope="lifespan")]
