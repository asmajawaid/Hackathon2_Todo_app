"""Database Connection Setup using SQLModel and Async Engine."""

from sqlmodel import create_engine, Session
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from ..config import settings

# Async engine for async operations
async_engine = create_async_engine(settings.DATABASE_URL)

# Session maker for async sessions
AsyncSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=async_engine,
    class_=AsyncSession
)

# Sync engine for sync operations (needed for some operations)
sync_engine = create_engine(settings.DATABASE_URL.replace('+asyncpg', ''))

def get_sync_session():
    """Get a synchronous database session."""
    with Session(sync_engine) as session:
        yield session

async def get_async_session():
    """Get an asynchronous database session."""
    async with AsyncSessionLocal() as session:
        yield session