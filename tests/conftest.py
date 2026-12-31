import asyncio
import os
import sys
from collections.abc import AsyncGenerator

import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy import URL, text
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlmodel.ext.asyncio.session import AsyncSession

sys.path.append(os.path.abspath("src"))


def pytest_asyncio_loop_factories(config, item):
    return {"default": (asyncio.SelectorEventLoop if sys.platform == "win32" else asyncio.new_event_loop)}


_db_host = os.environ["DB_HOST"]
_db_port = int(os.environ["DB_PORT"])
_db_user = os.environ["DB_USER"]
_db_pass = os.environ["DB_PASS"]
_db_name = os.environ["DB_NAME"]
_db_url = URL.create(
    drivername="postgresql+psycopg",
    username=_db_user,
    password=_db_pass,
    host=_db_host,
    port=_db_port,
    database=_db_name,
)
_engine = create_async_engine(_db_url)
_AsyncSessionLocal = async_sessionmaker(_engine, class_=AsyncSession, expire_on_commit=False)


@pytest.fixture
async def session() -> AsyncGenerator[AsyncSession]:
    async with _AsyncSessionLocal() as session:
        yield session


_truncate_sql = text("""
DO $$ DECLARE r RECORD; BEGIN
    FOR r IN (
        SELECT tablename FROM pg_tables
        WHERE schemaname = 'public' AND tablename != 'alembic_version'
    ) LOOP
        EXECUTE 'TRUNCATE TABLE public.' || quote_ident(r.tablename) || ' RESTART IDENTITY CASCADE';
    END LOOP;
END $$;
""")


@pytest.fixture(autouse=True)
async def clean_database():
    async with _engine.begin() as conn:
        await conn.execute(_truncate_sql)


@pytest.fixture
async def client() -> AsyncGenerator[AsyncClient]:
    from main import app

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac
