from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

from config import DB_URL

_engine = create_async_engine(DB_URL)
_AsyncSessionLocal = async_sessionmaker(_engine, class_=AsyncSession, expire_on_commit=False)


async def _get_session() -> AsyncGenerator[AsyncSession]:
    async with _AsyncSessionLocal() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(_get_session)]
