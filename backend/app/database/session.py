from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from app.config.database import db_settings


def create_engine():
    """Create the async engine with appropriate settings based on database type"""
    db_url = db_settings.DATABASE_URL

    # Check if it's a PostgreSQL URL to apply appropriate settings
    if "postgresql" in db_url.lower():
        # PostgreSQL-specific settings with proper connection handling for Neon
        engine = create_async_engine(
            db_url,
            pool_size=db_settings.POOL_SIZE,
            max_overflow=db_settings.MAX_OVERFLOW,
            pool_timeout=db_settings.POOL_TIMEOUT,
            pool_recycle=db_settings.POOL_RECYCLE,
            pool_pre_ping=True,  # Verify connections before use (helps with Neon idle disconnects)
            echo=False,  # Set to True for debugging SQL queries
        )
    else:
        # SQLite or other database types - use appropriate settings
        engine = create_async_engine(
            db_url,
            echo=False,  # Set to True for debugging SQL queries
            # SQLite doesn't support connection pooling in the same way
        )

    return engine


# Create the async engine dynamically
engine = create_engine()


# Create async session maker
AsyncSessionLocal = sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)


async def get_session():
    """Dependency to get async session"""
    async with AsyncSessionLocal() as session:
        yield session