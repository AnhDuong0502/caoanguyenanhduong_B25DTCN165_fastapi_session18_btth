from app.models.student import (
    StudentModel,
    DepartmentModel,
    EnrollmentModel,
    CourseModel,
)
from sqlalchemy.orm import Session, joinedload
from app.schema.student import EnrollmentCreate


def get_detail(db: Session, student_id: int):
    student = (
        db.query(StudentModel)
        .options(joinedload(StudentModel.department))
        .filter(StudentModel.id == student_id)
        .first()
    )

    if student is None:
        return None

    enrollments = (
        db.query(EnrollmentModel).filter(EnrollmentModel.student_id == student.id).all()
    )

    course_ids = [enrollment.course_id for enrollment in enrollments]
    # lấy danh sach id khóa học đã đăng ký của enrrolment này
    courses = db.query(CourseModel).filter(CourseModel.id.in_(course_ids)).all()
    # lấy các khóa học có id nằm trong course_ids, đây là khóa mà student dăng ký
    return {
        "id": student.id,
        "full_name": student.full_name,
        "status": student.status,
        "department": student.department,
        "courses": courses,
    }


def create_enrollment(db: Session, enrollment: EnrollmentCreate):
    student = (
        db.query(StudentModel).filter(StudentModel.id == enrollment.student_id).first()
    )
    if student is None:
        return "không tìm thấy sinh viên"
    elif student.status == "INACTIVE":
        return "Sinh viên đã nghỉ học"

    course = (
        db.query(CourseModel).filter(CourseModel.id == enrollment.course_id).first()
    )
    if course is None:
        return "không tìm thấy khóa học"
    elif course.status == "CLOSED":
        return "khóa học đã đóng"
    duplicate = (
        db.query(EnrollmentModel)
        .filter(
            EnrollmentModel.student_id == enrollment.student_id,
            EnrollmentModel.course_id == enrollment.course_id,
        )
        .first()
    )

    if duplicate:
        return "Sinh viên đã đăng ký khóa học"

    new_enrollment = EnrollmentModel(**enrollment.model_dump())
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment
