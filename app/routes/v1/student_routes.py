
from fastapi import APIRouter, Query
from fastapi.responses import JSONResponse

from app.services.student_services import get_students_v1
from app.utils.response import success_response, error_response


router = APIRouter(prefix="/students", tags=["Students V1"])


@router.get("/")
async def get_students_list(
    name: str | None = None,
    email: str | None = None,
    course: str | None = None,
    age: int | None = None,
    is_active: bool | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, gt=0, le=100)
):
    students = await get_students_v1(
        name=name,
        email=email,
        course=course,
        age=age,
        is_active=is_active,
        skip=skip,
        limit=limit
    )

    return success_response(
        status_code=200,
        message="Students retrieved successfully",
        data=[student.model_dump(mode="json") for student in students]
    )
