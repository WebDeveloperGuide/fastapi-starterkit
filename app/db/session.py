from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Example:
# postgresql+asyncpg://user:password@localhost:5432/dbname

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL is not set. Please configure it in your environment (.env or system variables)."
    )

# Create async engine (production-style settings)
engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,
)

# Session factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)


# Dependency (IMPORTANT for FastAPI)
async def get_db():
    """
    Creates a new DB session per request and closes it automatically.
    """
    async with AsyncSessionLocal() as session:
        yield session
