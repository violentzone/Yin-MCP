from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy import URL


from utils.settings import settings


url = URL.create('postgresql+asyncpg', settings.database_username, settings.database_password,
          host=settings.database_host, port=settings.database_port, database=settings.database_name)
aengine = create_async_engine(url)
session_factory = async_sessionmaker(aengine, expire_on_commit=False)


@asynccontextmanager
async def get_session() -> AsyncIterator[AsyncSession]:
    """Yield a session that commits on success and rolls back on error.

    Yields:
        An open `AsyncSession` bound to the shared engine.
    """
    async with session_factory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise