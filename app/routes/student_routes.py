from fastapi import APIRouter

from app.schemas.student_schema import StudentCreate, StudentUpdate
from app.services.student_services import student_service
from app.utils.exception_handler import handle_exceptions
from app.utils.response import success_response

router = APIRouter(prefix="/students", tags=["Common Student APIs"])


@router.post("/", status_code=201)
@handle_exceptions
async def add_student(student_data: StudentCreate):
    student = await student_service.create_student(student_data)

    return success_response(
        status_code=201,
        message="Student created successfully",
        data=student.model_dump(mode="json"),
    )


@router.put("/{student_id}")
@handle_exceptions
async def edit_student(student_id: str, student_data: StudentUpdate):
    student = await student_service.update_student(student_id, student_data)

    if student is None:
        from fastapi.responses import JSONResponse

        from app.utils.response import error_response

        return JSONResponse(
            status_code=404,
            content=error_response(status_code=404, message="Student not found"),
        )

    return success_response(
        status_code=200,
        message="Student updated successfully",
        data=student.model_dump(mode="json"),
    )


@router.delete("/{student_id}")
@handle_exceptions
async def remove_student(student_id: str):
    student = await student_service.delete_student(student_id)

    if student is None:
        from fastapi.responses import JSONResponse

        from app.utils.response import error_response

        return JSONResponse(
            status_code=404,
            content=error_response(status_code=404, message="Student not found"),
        )

    return success_response(
        status_code=200,
        message="Student deleted successfully",
        data=student.model_dump(mode="json"),
    )
