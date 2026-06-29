# 1. Phân tích Input / Output
# Input
# API:POST /students
# Request Body (JSON)

# Output thành công
# {
#     "message": "Đăng ký học viên thành công",
#     "data": student
# }
# Output thất bại
# Thiếu email
# FastAPI tự trả: 422 Validation Error
# Email sai: 422 Validation Error
# Email đã tồn tại
# {"detail": "Email đã tồn tại trong hệ thống"}

# 2. Đề xuất 2 giải pháp
# Giải pháp 1
# Không dùng Pydantic.
# Nhận
# student: dict
# Sau đó tự kiểm tra
# if "email" not in student:
# ...
# if len(student["full_name"]) < 3:
# ...
# if "@" not in student["email"]:
# ...

# Giải pháp 2
# class Student(BaseModel):
# Khai báo luôn
# kiểu dữ liệu
# độ dài
# email
# Sau đó chỉ cần kiểm tra email trùng.

# Phần 2. So sánh
# | Tiêu chí         | Giải pháp 1 (dict) | Giải pháp 2 (BaseModel) |
# | Dễ hiểu          | Trung bình         | Dễ                      |
# | Số dòng code     | Nhiều              | Ít                      |
# | Kiểm soát lỗi    | Thủ công           | Tự động                 |
# | Cấu trúc dữ liệu | Không rõ ràng      | Rõ ràng                 |

# Chọn Giải pháp 2 (BaseModel)
# Lý do, code ngắn hơn, FastAPI tự validate

from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()
students = [
    {
    "full_name": "Nguyen Van A",
    "email": "vana.gmail.com",
    "age": 20,
    "course": "python",
    "phone": "0987654321"
    }
]

class Student(BaseModel):
    full_name: str = Field(min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str

@app.post('/students', status_code=201)
def create_student(student: Student):
    for s in students:
        if s['email'] == student.email:
            return {
                "detail": "Email đã tồn tại trong hệ thống"
            }

    students.append(student.model_dump())
    return {
        'message': 'Đăng ký học viên thành công',
        'data': student
    }
