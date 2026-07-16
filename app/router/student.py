from fastapi import status, HTTPException, Depends, APIRouter
from database import Base, engine, get_db
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.schema.student import (
    StudentDetailResponse,
    EnrollmentResponse,
    EnrollmentCreate,
)
from app.service.student import get_detail, create_enrollment

router = APIRouter(prefix="/students", tags=["students"])


@router.get("/students/{student_id}", response_model=StudentDetailResponse)
def get_student_detail(student_id: int, db: Session = Depends(get_db)):
    student = get_detail(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên cần lấy chi tiết",
        )

    return student


@router.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_en(enrollment: EnrollmentCreate, db: Session = Depends(get_db)):
    result = create_enrollment(db, enrollment)

    if result == "không tìm thấy sinh viên":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)

    if result == "Sinh viên đã nghỉ học":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)

    if result == "không tìm thấy khóa học":
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=result)

    if result == "Khóa học đã đóng":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)

    if result == "Sinh viên đã đăng ký khóa học":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=result)

    return result
