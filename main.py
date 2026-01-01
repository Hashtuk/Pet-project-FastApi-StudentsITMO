from fastapi import Depends, FastAPI

from contextlib import asynccontextmanager

from DB import Model, engine, create_tables, delete_tables
from router import router as student_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    print('База удалена')
    await create_tables()
    print('База создана')
    yield
    print('Выключение')

# @asynccontextmanager
# async def lifespan(app: FastAPI):
#     async with engine.begin() as conn:
#         await conn.run_sync(Model.metadata.drop_all)
#     print('База удалена')
#     async with engine.begin() as conn:
#         await conn.run_sync(Model.metadata.create_all)
#     print('База создана')
#     yield
#     print('Выключение')


app = FastAPI(lifespan=lifespan)
app.include_router(student_router)


 

 