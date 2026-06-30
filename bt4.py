from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr


app = FastAPI()


students_db = [
    {
        "id": 1,
        "full_name": "Nguyen Van B",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "web",
        "phone": "0123456789"
    }
]

# 2. Thiết kế Pydantic Model để Validate dữ liệu đầu vào (Giải pháp 2)
class StudentCreate(BaseModel):
 
    full_name: str = Field(..., min_length=3, description="Họ tên học viên không được để trống và từ 3 ký tự trở lên")
    

    email: EmailStr = Field(..., description="Email học viên phải đúng định dạng")
    
    age: int = Field(..., gt=0, description="Tuổi học viên phải là số dương")
    course: str = Field(..., description="Khóa học đăng ký")
    phone: str = Field(..., description="Số điện thoại liên hệ")



@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student_data: StudentCreate):
    """
    API thêm mới một học viên. 
    Dữ liệu gửi lên sẽ tự động được Pydantic validate (Bẫy 1 và Bẫy 2).
    Vào đến thân hàm ta chỉ cần xử lý logic kiểm tra trùng dữ liệu (Bẫy 3).
    """
    
 
    for student in students_db:
        if student["email"] == student_data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại trong hệ thống"
            )
            

    new_id = students_db[-1]["id"] + 1 if students_db else 1
    

    new_student = {
        "id": new_id,
        "full_name": student_data.full_name,
        "email": student_data.email,
        "age": student_data.age,
        "course": student_data.course,
        "phone": student_data.phone
    }
    

    students_db.append(new_student)
    

    return {
        "message": "Thêm mới học viên thành công",
        "data": new_student
    }