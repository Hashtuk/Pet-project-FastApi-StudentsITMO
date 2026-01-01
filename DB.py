from typing import Optional
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


engine = create_async_engine("sqlite+aiosqlite:///studentsITMO.db")

new_session = async_sessionmaker(engine, expire_on_commit=False)


class Model(DeclarativeBase):
    pass


class StudentsORM(Model):
    __tablename__= "students"
    
    name: Mapped[str] = mapped_column(index=True)
    age: Mapped[int] = mapped_column(index=True)
    higher_education: Mapped[Optional[bool]]
    payment_status: Mapped[bool] = mapped_column(index=True)
    id: Mapped[int] = mapped_column(primary_key=True)
    

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.create_all)
        
        
async def delete_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Model.metadata.drop_all)        