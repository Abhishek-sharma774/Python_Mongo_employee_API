from fastapi import APIRouter, Query

from app.services.student_services import student_service
from app.utils.exception_handler import handle_exceptions
from app.utils.response import success_response

router = APIRouter(prefix="/students", tags=["Students V1"])


@router.get("/")
@handle_exceptions
async def get_students_list(
    name: str | None = None,
    email: str | None = None,
    course: str | None = None,
    age: int | None = None,
    is_active: bool | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, gt=0, le=100),
):
    students = await student_service.get_students_v1(
        name=name,
        email=email,
        course=course,
        age=age,
        is_active=is_active,
        skip=skip,
        limit=limit,
    )

    return success_response(
        status_code=200,
        message="Students retrieved successfully",
        data=[student.model_dump(mode="json") for student in students],
    )
