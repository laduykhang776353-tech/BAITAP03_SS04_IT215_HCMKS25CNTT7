from fastapi import FastAPI, HTTPException, status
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

class RegistrationCreate (BaseModel):
    student_id: int
    course_id: int


@app.post('/registration', status_code=status.HTTP_201_CREATED)
def create_registration (registration: RegistrationCreate):
    count = 0
    # Kiểm tra student_id và course_id có tồn tại không
    for r in registrations:
        if (r["student_id"] == registration.student_id and r["course_id"] == registration.course_id):
            raise HTTPException(
                status_code=400,
                detail="Student already registration this course"
            )
        if r["course_id"] == registration.course_id:
            count += 1
    
    for c in courses:
        if c["id"] == registration.course_id:
            if count >= c["capacity"]:
                raise HTTPException(
                    status_code=400,
                    detail= "Course is full"
                )
            
    new_registration = {
        "id": len(registrations) + 1,
        "student_id": registration.student_id,
        "course_id": registration.course_id
    }
    registrations.append(new_registration)

    return {
        "message": "Đăng ký thành công",
        "data": new_registration
    }

