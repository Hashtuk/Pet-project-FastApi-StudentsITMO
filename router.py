# from typing import Annotated
from fastapi import APIRouter, Form, HTTPException #Depends

from repository import StudentRepository
from schemas import SstudentDelete, SstudentPostExample, Sstudentget, Sstudentpost


router = APIRouter(prefix="/students", tags=["Студенты"])

# @router.post("")
# async def add_student(student: Annotated[Sstudentpost, Depends()]):
#     student_id = await StudentRepository.add_one(student)
#     return {"Created": True, "student_id": student_id}


@router.post("", response_model=SstudentPostExample)
async def add_student(
    name: str = Form(...),
    age: int = Form(...),
    higher_education: bool = Form(None),
    payment_status: bool = Form(...)
):
    student_data = Sstudentpost(
        name=name,
        age=age,
        payment_status=payment_status,
        higher_education=higher_education
    )
    student_id = await StudentRepository.add_one(student_data)
    return {"Created": True, "student_id": student_id}


@router.get("", response_model=list[Sstudentget])
async def get_students():
    students = await StudentRepository.find_all()
    return students


@router.get("/{student_id}", response_model=Sstudentget)
async def get_one_student(student_id: int):
    student = await StudentRepository.find_one(student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Студент не найден")
    return student 


@router.put("/{student_id}", response_model=Sstudentget)
async def update_one_student(student_id: int,
                     name: str = Form(...),
                    age: int = Form(...),
                    higher_education: bool = Form(None),
                    payment_status: bool = Form(...)):
    student_data = Sstudentpost(
        name=name,
        age=age,
        payment_status=payment_status,
        higher_education=higher_education
    )
    updated_student = await StudentRepository.update_one(student_id, student_data)
    if updated_student is None:
        raise HTTPException(status_code=404, detail="Студент не найден")
    return updated_student 


@router.delete("/{student_id}", response_model=SstudentDelete)
async def delete_one_student(student_id: int):
    deleted_student = await StudentRepository.delete_one(student_id)
    if deleted_student is None:
        raise HTTPException(status_code=404, detail="Студент не найден")
    return {"Deleted": True, "student_id": deleted_student}