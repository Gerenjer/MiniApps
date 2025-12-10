from sqlalchemy import ForeignKey, String, BigInteger, Integer, Column, String, bool
from sqlalchemy.orm import Mapped, DeclarativeBase, mapped_column 
from sqlalchemy.ext.asyncio import AsyncAttrs, async_sessionmaker, create_async_engine

engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite', echo=True)

async_session = async_sessionmaker(bind=engine, expire_on_commit=False)


class Base(AsyncAttrs, DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    tg_id = Column(BigInteger, nullable=False)#К какому тг акку он относится


class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True)
    title = Column(String, String(128), nullable=False)
    completed = Column(bool, default=False)
    
    #при удалении записи из родительской таблицы также удаляются все связанные с ней записи из дочерней таблицы - CASCADE
    user = Column(Integer, ForeignKey('users.id', onedelete='CASCADE')) 

async def init_db():
    async with engine.begin() as conn:
        await conn.run_async(Base.metadata.create_all)
        