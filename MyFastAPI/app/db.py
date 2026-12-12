
from collections.abc import AsyncIterator
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.models import Base

# DATABASE_URL = "sqlite+aiosqlite:///database.db"
# For MySQL, install aiomysql and use mysql+aiomysql://root:your_password@localhost:3306/my_database.
DATABASE_URL = "mysql+aiomysql://root@localhost:3306/test"


async_engine = create_async_engine(DATABASE_URL, echo=True)
session_factory = async_sessionmaker(
    bind=async_engine,
    expire_on_commit=False,
)

async def init_db() -> None:
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

async def get_session() -> AsyncIterator[AsyncSession]:
    async with session_factory() as session:
        yield session

