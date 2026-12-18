from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, status

from database import get_connection, init_db
from models import Student, StudentCreate, StudentUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="AZTU_Student API",
    description="A simple REST API for managing students.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {"message": "AZTU_Student API"}


@app.get("/students", response_model=list[Student])
def get_students():
    with get_connection() as connection:
        students = connection.execute(
            "SELECT id, name, age FROM students ORDER BY id"
        ).fetchall()
        return [dict(student) for student in students]


@app.post(
    "/students",
    response_model=Student,
    status_code=status.HTTP_201_CREATED
)
def add_student(student: StudentCreate):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO students (name, age) VALUES (?, ?)",
            (student.name, student.age)
        )
        return {"id": cursor.lastrowid, **student.model_dump()}


@app.get("/students/{student_id}", response_model=Student)
def get_student(student_id: int):
    with get_connection() as connection:
        student = connection.execute(
            "SELECT id, name, age FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

        if student is None:
            raise HTTPException(status_code=404, detail="Student not found")

        return dict(student)


@app.put("/students/{student_id}", response_model=Student)
def update_student(student_id: int, updated_student: StudentUpdate):
    with get_connection() as connection:
        cursor = connection.execute(
            "UPDATE students SET name = ?, age = ? WHERE id = ?",
            (updated_student.name, updated_student.age, student_id)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")

        return {"id": student_id, **updated_student.model_dump()}


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with get_connection() as connection:
        cursor = connection.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Student not found")

        return {"message": "Student deleted"}
