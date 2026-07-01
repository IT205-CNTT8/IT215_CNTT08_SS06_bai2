# Phần 1: Chỉ ra lỗi bằng test case

# Test case 1
# Dữ liệu gửi lên:
# student_id = "SV001"
# course_id = 1
# Kết quả hiện tại: API vẫn đăng ký thành công.
# Kết quả đúng mong muốn: API phải báo lỗi vì học viên đã đăng ký khóa học này.
# Lỗi phát hiện: Không kiểm tra đăng ký trùng.

# Test case 2
# Dữ liệu gửi lên:
# student_id = "SV002"
# course_id = 1
# Kết quả hiện tại: API vẫn đăng ký thành công.
# Kết quả đúng mong muốn: API phải báo lỗi vì học viên đã đăng ký khóa học này.
# Lỗi phát hiện: Cho phép học viên đăng ký cùng một khóa học nhiều lần.

# Phần 2. Source code sau khi sửa
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]


class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):

    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Student has already enrolled in this course"
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }