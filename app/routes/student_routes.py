
from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.utils.response import success_response, error_response
from app.schemas.student_schema import StudentCreate, StudentUpdate
from app.services.student_services import (
    create_student,
    update_student,
    delete_student,
    DuplicateEmailError,
    NoUpdateDataError
)


router = APIRouter(prefix="/students", tags=["Common Student APIs"])


@router.post("/", status_code=201)
async def add_student(student_data: StudentCreate):
    try:
        student = await create_student(student_data)

    except DuplicateEmailError:
        return JSONResponse(
            status_code=409,
            content=error_response(
                status_code=409,
                message="Email already exists"
            )
        )

    return success_response(
        status_code=201,
        message="Student created successfully",
        data=student.model_dump(mode="json")
    )


@router.put("/{student_id}")
async def edit_student(student_id: str, student_data: StudentUpdate):
    try:
        student = await update_student(student_id, student_data)

    except ValueError:
        return JSONResponse(
            status_code=400,
            content=error_response(
                status_code=400,
                message="Invalid student ID"
            )
        )

    except DuplicateEmailError:
        return JSONResponse(
            status_code=409,
            content=error_response(
                status_code=409,
                message="Email already exists"
            )
        )

    except NoUpdateDataError:
        return JSONResponse(
            status_code=400,
            content=error_response(
                status_code=400,
                message="No fields provided for update"
            )
        )

    if student is None:
        return JSONResponse(
            status_code=404,
            content=error_response(
                status_code=404,
                message="Student not found"
            )
        )

    return success_response(
        status_code=200,
        message="Student updated successfully",
        data=student.model_dump(mode="json")
    )


@router.delete("/{student_id}")
async def remove_student(student_id: str):
    try:
        student = await delete_student(student_id)

    except ValueError:
        return JSONResponse(
            status_code=400,
            content=error_response(
                status_code=400,
                message="Invalid student ID"
            )
        )

    if student is None:
        return JSONResponse(
            status_code=404,
            content=error_response(
                status_code=404,
                message="Student not found"
            )
        )

    return success_response(
        status_code=200,
        message="Student deleted successfully",
        data=student.model_dump(mode="json")
    )
