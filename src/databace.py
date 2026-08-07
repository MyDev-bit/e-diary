import sys
from pathlib import Path

from sqlalchemy import NullPool
from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from src.core.config.config import settings

engine = create_async_engine(str(settings.DB.url))


async_session_maker = async_sessionmaker(engine, expire_on_commit=True)
engine_null_pool = create_async_engine(str(settings.DB.url(mode="async")), poolclass=NullPool)
async_session_maker_null_pool = async_sessionmaker(bind=engine_null_pool)

class Base(DeclarativeBase):
    pass
