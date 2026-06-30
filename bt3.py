from fastapi import FastAPI, status
from pydantic import BaseModel
app = FastAPI()
students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]
class RegistrationCreate(BaseModel):
    student_id: int
    course_id: int
@app.post("/registrations", status_code=status.HTTP_201_CREATED)
def create_registration(payload: RegistrationCreate):
    student_check = False
    for student in students:
        if student["id"] == payload.student_id:
            student_check = True
            break
    if not student_check:
        return {"detail": "Student not found"}
    check_course = None
    for course in courses:
        if course["id"] == payload.course_id:
            check_course = course
            break
    if check_course is None:
        return {"detail": "Course not found"}
    for regis in registrations:
        if regis["student_id"] == payload.student_id and regis["course_id"] == payload.course_id:
            return {"detail": "Student already registered this course"}
    current_enrolled = 0
    for regis in registrations:
        if regis["course_id"] == payload.course_id:
            current_enrolled += 1
    if current_enrolled >= check_course["capacity"]:
        return {"detail": "Course is full"}
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": payload.student_id,
        "course_id": payload.course_id
    }
    registrations.append(new_registration)
    return {
        "message": "Registration created successfully",
        "data": new_registration
    }