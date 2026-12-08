from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from beanie import PydanticObjectId
from pydantic import BaseModel
from routes.uploadPdf import router as pdf_router
from database import connect_to_mongo
from models import Student


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await connect_to_mongo()
    yield
    await client.close()


app = FastAPI(
    title="VidyaSetu Starter API",
    version="0.2.0",
    lifespan=lifespan,
)


class StudentCreate(BaseModel):
    name: str
    class_name: str
    stream: str | None = None

app.include_router(pdf_router)

@app.get("/")
async def health_check():
    return {"status": "ok", "message": "FastAPI + MongoDB (Beanie) server is running!"}


@app.get("/students")
async def get_students(class_name: str | None = None):
    if class_name is None:
        students = await Student.find_all().to_list()
    else:
        students = await Student.find(Student.class_name == class_name).to_list()

    return {"students": students}


@app.get("/students/{student_id}")
async def get_student(student_id: str):
    try:
        object_id = PydanticObjectId(student_id)
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid student ID format")

    student = await Student.get(object_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


@app.post("/students", status_code=201)
async def create_student(payload: StudentCreate):
    student = Student(
        name=payload.name,
        class_name=payload.class_name,
        stream=payload.stream,
    )
    await student.insert()
    return student
