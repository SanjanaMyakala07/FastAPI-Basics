from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    age: int
    grade: str

s1= []

# Welcome route
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}

# Get all students
@app.get("/students")
def get_students():
    return s1

# Get student by ID
@app.get("/students/{student_id}")
def get_stu(student_id: int):
    for student in s1:
        if student.id == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

# Add new Student    
@app.post("/students")    
def add_student(student: Student):
    for s in s1:
        if s.id == student.id:
            raise HTTPException(status_code=400, detail="Student ID already exists")
    s1.append(student)
    return student

# Update Student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
    for student in s1:
        if student.id == student_id:
            s1.remove(student)     # remove old student
            s1.append(updated_student)  # add new data
            return updated_student
    raise HTTPException(status_code=404, detail="Student not found")
# @app.put("/students/{student_id}")
# def update_student(student_id: int, updated_student: Student):
#     for student in s1:
#         if student.id == student_id:
#             student.name = updated_student.name
#             student.age = updated_student.age
#             student.grade = updated_student.grade
#             return student
#     raise HTTPException(status_code=404, detail="Student not found")


# Delete Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    for student in s1:
        if student.id == student_id:
            s1.remove(student)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")
