from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from redis.asyncio import Redis

from config import REDIS_URL


async def get_redis() -> AsyncGenerator[Redis]:
    async with Redis.from_url(REDIS_URL) as redis:
        yield redis


RedisDep = Annotated[Redis, Depends(get_redis, scope="lifespan")]
