from fastapi import FastAPI
from app.database import engine, Base
from app.routers import student 

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    description="Hệ thống API quản lý sinh viên - Bài tập Hackathon",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "Welcome to Student Management API. Go to /docs to test endpoints."}


app.include_router(student.router)