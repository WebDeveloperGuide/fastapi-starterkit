from app.db.base import Base
from app.db.session import engine


async def init_db():
    """
    Creates all tables in database.
    (For dev only — production uses Alembic migrations)
    """
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
