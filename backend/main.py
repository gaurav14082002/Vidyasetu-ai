from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="VidyaSetu Starter API", version="0.1.0")


class StudentCreate(BaseModel):
    name: str
    class_name: str
    stream: str | None = None


students_db = [
    {"id": 1, "name": "Aarav Sharma", "class_name": "11", "stream": "Science"},
    {"id": 2, "name": "Diya Patel", "class_name": "10", "stream": None},
]


@app.get("/")
def health_check():
    return {"status": "ok", "message": "FastAPI server is running!"}


@app.get("/students")
def get_students(class_name: str | None = None):
    if class_name is None:
        return {"students": students_db}

    filtered = [s for s in students_db if s["class_name"] == class_name]
    return {"students": filtered}


@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students_db:
        if student["id"] == student_id:
            return student

    raise HTTPException(status_code=404, detail="Student not found")


@app.post("/students", status_code=201)
def create_student(payload: StudentCreate):
    new_student = {
        "id": len(students_db) + 1,
        "name": payload.name,
        "class_name": payload.class_name,
        "stream": payload.stream,
    }
    students_db.append(new_student)
    return new_student
