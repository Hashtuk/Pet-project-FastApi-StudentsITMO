from sqlalchemy import delete, select, update
from DB import StudentsORM, new_session
from schemas import SstudentDelete, Sstudentget, Sstudentpost
from sqlalchemy.exc import NoResultFound

class StudentRepository:
    @classmethod
    async def add_one(cls, data: Sstudentpost) -> int:
        async with new_session() as session:
            student_dict = data.model_dump()
            student = StudentsORM(**student_dict)
            session.add(student)
            await session.flush()
            await session.commit()
            return student.id
            
            
    @classmethod
    async def find_all(cls) -> list[Sstudentget]:
        async with new_session() as session:
            query = select(StudentsORM)
            result = await session.execute(query)
            student_models = result.scalars().all()
            #student_schemas = [Sstudentget.model_validate(student_model) for student_model in student_models]
            return student_models
            
            
    @classmethod
    async def find_one(cls, student_id: int) -> Sstudentget:
        async with new_session() as session:
            query = select(StudentsORM).where(StudentsORM.id == student_id)
            result = await session.execute(query)
            try:
                student_model = result.scalars().one()
                return student_model
            except NoResultFound:
                return None
            
            
    @classmethod
    async def update_one(cls, student_id: int, data: Sstudentpost) -> Sstudentget | None:
        async with new_session() as session:
            query = update(StudentsORM).where(StudentsORM.id == student_id).values(**data.model_dump()).returning(StudentsORM)
            result = await session.execute(query)
            updated_student = result.scalars().first()
            if updated_student is None:
                return None
            await session.commit()
            return updated_student
            
            
    @classmethod
    async def delete_one(cls, student_id: int) -> int | None:
        async with new_session() as session:
            query = delete(StudentsORM).where(StudentsORM.id == student_id).returning(StudentsORM.id)
            result = await session.execute(query)
            deleted_student = result.scalar()
            if deleted_student is None:
                return None
            await session.commit()
            return deleted_student