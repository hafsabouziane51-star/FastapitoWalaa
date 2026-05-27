
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# قاعدة بيانات وهمية
students = ["Ali", "Sara"]

# شكل البيانات
class Student(BaseModel):
    name: str

# ======================
# 🟢 CREATE
# ======================
@app.post("/students")
def create_student(student: Student):
    students.append(student.name)
    return {"message": "Student added", "data": students}

# ======================
# 🔵 READ
# ======================
@app.get("/students")
def get_students():
    return {"data": students}

# ======================
# 🟡 UPDATE
# ======================
@app.put("/students/{index}")
def update_student(index: int, student: Student):

    # حماية من الخطأ
    if index < 0 or index >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    students[index] = student.name
    return {"message": "Student updated", "data": students}

# ======================
# 🔴 DELETE
# ======================
@app.delete("/students/{index}")
def delete_student(index: int):

    # حماية من الخطأ
    if index < 0 or index >= len(students):
        raise HTTPException(status_code=404, detail="Student not found")

    removed = students.pop(index)
    return {"message": f"{removed} deleted", "data": students}