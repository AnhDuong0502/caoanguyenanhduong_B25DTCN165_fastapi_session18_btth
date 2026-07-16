from fastapi import FastAPI
from database import Base, engine
import app.models.student

from app.router.student import router as student_router

Base.metadata.create_all(bind=engine)
app = FastAPI(title="API quản lý Sinh viên")

app.include_router(student_router)


@app.get("/check")
def check_system():
    return {"message": "Hệ thống đang hoạt động"}
