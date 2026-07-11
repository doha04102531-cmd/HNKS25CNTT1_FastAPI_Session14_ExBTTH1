from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.student import StudentCreate
from app.services.student import (
    get_all_students,
    get_student_by_id,
    create_new_student,
    update_existing_student,
    delete_existing_student
)

router = APIRouter(
    prefix="/students",
    tags=["Students Management"]
)

@router.get("/")
def get_students(db: Session = Depends(get_db)):
    return get_all_students(db)

@router.get("/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_by_id(db, student_id)
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.post("/", status_code=201)
def create_student(student_data: StudentCreate, db: Session = Depends(get_db)):
    return create_new_student(db, student_data)

@router.put("/{student_id}")
def update_student(student_id: int, student_data: StudentCreate, db: Session = Depends(get_db)):
    updated_student = update_existing_student(db, student_id, student_data)
    if not updated_student:
        raise HTTPException(status_code=404, detail="Student not found")
    return updated_student

@router.delete("/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    success = delete_existing_student(db, student_id)
    if not success:
        raise HTTPException(status_code=404, detail="Student not found")
    return {"message": "Student deleted successfully"}