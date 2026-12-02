from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, Field, ValidationError
import sqlite3

DATABASE = "students.db"

app = FastAPI(title="Student Management System")
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


class Student(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    age: int = Field(ge=3, le=100)
    gender: str
    marks: int = Field(ge=0, le=100)
    course: str
    image: str = ""
    status: int = Field(ge=0, le=1)


def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                gender TEXT NOT NULL,
                marks INTEGER NOT NULL,
                course TEXT NOT NULL,
                image TEXT,
                status INTEGER NOT NULL DEFAULT 1
            )
        """)


create_table()


def get_student(student_id: int):
    with get_connection() as connection:
        return connection.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()


@app.get("/")
def home_page(request: Request, search: str = "", course: str = ""):
    with get_connection() as connection:
        query = "SELECT * FROM students WHERE name LIKE ?"
        values = [f"%{search.strip()}%"]

        if course:
            query += " AND course = ?"
            values.append(course)

        query += " ORDER BY id DESC"
        students = connection.execute(query, values).fetchall()

        total = connection.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        present = connection.execute(
            "SELECT COUNT(*) FROM students WHERE status = 1"
        ).fetchone()[0]
        average = connection.execute(
            "SELECT ROUND(AVG(marks), 1) FROM students"
        ).fetchone()[0] or 0
        courses = connection.execute(
            "SELECT DISTINCT course FROM students WHERE course != '' ORDER BY course"
        ).fetchall()

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "students": students,
            "total": total,
            "present": present,
            "average": average,
            "courses": courses,
            "search": search,
            "selected_course": course,
        },
    )


@app.get("/students/add")
def add_student_page(request: Request):
    return templates.TemplateResponse(
        request=request, name="add.html", context={"error": ""}
    )


@app.post("/students/add")
def add_student(
    name: str = Form(),
    age: int = Form(),
    gender: str = Form(),
    marks: int = Form(),
    course: str = Form(),
    image: str = Form(""),
    status: int = Form(),
):
    try:
        student = Student(
            name=name.strip(), age=age, gender=gender,
            marks=marks, course=course.strip(), image=image.strip(), status=status
        )
    except ValidationError:
        return RedirectResponse(url="/students/add?error=validation", status_code=303)

    with get_connection() as connection:
        connection.execute("""
            INSERT INTO students (name, age, gender, marks, course, image, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            student.name, student.age, student.gender, student.marks,
            student.course, student.image, student.status
        ))

    return RedirectResponse(url="/", status_code=303)


@app.get("/students/{student_id}")
def student_details(request: Request, student_id: int):
    student = get_student(student_id)
    if student is None:
        return templates.TemplateResponse(
            request=request, name="not_found.html", context={}, status_code=404
        )
    return templates.TemplateResponse(
        request=request, name="student.html", context={"student": student}
    )


@app.get("/students/edit/{student_id}")
def edit_student_page(request: Request, student_id: int):
    student = get_student(student_id)
    if student is None:
        return templates.TemplateResponse(
            request=request, name="not_found.html", context={}, status_code=404
        )
    return templates.TemplateResponse(
        request=request, name="edit.html", context={"student": student}
    )


@app.post("/students/edit/{student_id}")
def update_student(
    student_id: int,
    name: str = Form(),
    age: int = Form(),
    gender: str = Form(),
    marks: int = Form(),
    course: str = Form(),
    image: str = Form(""),
    status: int = Form(),
):
    if get_student(student_id) is None:
        return RedirectResponse(url="/", status_code=303)

    try:
        student = Student(
            name=name.strip(), age=age, gender=gender,
            marks=marks, course=course.strip(), image=image.strip(), status=status
        )
    except ValidationError:
        return RedirectResponse(url=f"/students/edit/{student_id}?error=validation", status_code=303)

    with get_connection() as connection:
        connection.execute("""
            UPDATE students
            SET name = ?, age = ?, gender = ?, marks = ?,
                course = ?, image = ?, status = ?
            WHERE id = ?
        """, (
            student.name, student.age, student.gender, student.marks,
            student.course, student.image, student.status, student_id
        ))

    return RedirectResponse(url=f"/students/{student_id}", status_code=303)


@app.post("/students/delete/{student_id}")
def delete_student(student_id: int):
    with get_connection() as connection:
        connection.execute("DELETE FROM students WHERE id = ?", (student_id,))
    return RedirectResponse(url="/", status_code=303)
