from sqlalchemy import NullPool
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from src.config import settings

engine = create_async_engine(settings.DB_URL)

if settings.DB_TYPE == "sqlite":
    engine = create_async_engine(settings.SQLITE_DB_URL)

async_session_maker = async_sessionmaker(engine, expire_on_commit=True)
engine_null_pool = create_async_engine(settings.DB_URL, poolclass=NullPool)
async_session_maker_null_pool = async_sessionmaker(bind=engine_null_pool)

class Base(DeclarativeBase):
    pass
