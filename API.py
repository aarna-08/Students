from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from fastapi.encoders import jsonable_encoder
from DB import *
from fastapi.middleware.cors import CORSMiddleware
from Subjects import Subjects
from Student import Student
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
db = DB()
@app.get("/students")
def students():
    students_ = db.get_students()
    return jsonable_encoder(students_)

@app.post("/add_student")
async def add_student(request: Request):
    data = await request.json()
    print(f"Data is {data}")
    # Convert nested subject dicts into Subject objects
    subject_objs = [
        Subjects(
            name=s["name"],
            total_marks=s["total_marks"],
            marks_obtained=s["marks_obtained"],
        )
        for s in data["subjects"]
    ]

    # Instantiate your Student class
    new_student = Student(
        name=data["name"],
        grade=data["grade"],
        num_subjects=data["num_subjects"]
    )
    new_student.add_subjects(subject_objs)
    id = db.add_students([new_student])
    return {
         "message":"student added",
         "student_name": id
        }

@app.delete("/delete_student/{student_id}")
def delete_student(student_id: int):
    print(f"Student ID is {student_id}")
    student = db.delete_student(student_id)
    return {
        "message":"student deleted",
        "student_id": student_id
    }

