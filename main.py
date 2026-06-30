from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI(
    title= "Manager Student",
    description="Đây là API quản lí sinh viên",
    version="1.0.1"
)

class StudentSchema(BaseModel):
    username: str
    password: str 
    age: int
    status: bool = True
    
student_db = [
    {"id":1,"username":"Minh Nghia","password":"123","age": 19,"status":True},
    {"id":2,"username":"nhat huy","password":"456","age":19,"satatus": False} 
]
# @app.get("/students",tags=["Students"])
# def get_all_std():
#     return {
#         "status_code": 200,
#         "message" : "Lấy danh sách thành công !",
#         "data": student_db
#     }
@app.post("/students",tags=["Add Student"])
def add_std(student: StudentSchema):
    student_id = len(student_db)+1
    new_std ={
        "id": student_id,
        "username": student.username,
        "password": student.password
    }
    student_db.append(new_std)
    return {
        "status_code": 201,
        "message" : "Thêm sinh viên thành công",
        "data": new_std
    }

@app.get("/students/{student_id}",tags=["Students"])
def  get_std (student_id: int):
    for student in student_db:
        if student_id == student.get("id"):
            return {
                 "status_code": 200,
        "message" : "Lấy danh sách thành công !",
        "data": student
            }
    return {
        "message":"Không tìm thấy"
    }

@app.get("/students", tags=["Students"],summary="Lấy DS sinh viên theo điều kiện")
def get_students(
    keyword: str,
    limit: int,
):
    list_stu = []
    for std in student_db:
        if keyword.lower() in std.get("username").lower():
            list_stu.append(std)
    if list_stu:
            result = list_stu[:limit]
            return {
                "status": 201,
                "message": "Đã tìm thấy !",
                "data" : result
            }
    else:
            return {
                "message":"Không tìm thấy !"
        }
    

@app.delete("/students/{student_id}",tags=["DELETE Student"])
def del_std(student_id: int):
     for std in student_db:
          if student_id == std.get("id"):
               student_db.remove(std)
               return{
                    "status_code": 201,
                    "message":"Xóa thành công !"
               }
     return {
                "message":"Không tìm thấy !"
        }

@app.put("/students/{student_id}",tags=["Put Student"])
def put_std(student_id: int,student: StudentSchema):
    student_find = next((std for std in student_db if student_id == std.get("id")) ,None)
    if student_find is None:
               raise HTTPException (
                    status_code= 400,
                    detail="Không tìm thấy !"
               )
     
    student_find["username"] = student.username
    student_find["password"] = student.password
    student_find["age"] = student.age
    return{
        "status_code": 201,
        "message":"Cập nhật thành công !",
        "data": student_find
    }