from fastapi import APIRouter, Query

from app.services.student_services import student_service
from app.utils.exception_handler import handle_exceptions
from app.utils.response import success_response

router = APIRouter(prefix="/students", tags=["Students V2"])


@router.get("/")
@handle_exceptions
async def get_students_list(
    search: str | None = Query(
        default=None, description="You can search by name, age, course, or email"
    ),
    is_active: bool | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, gt=0, le=100),
):
    students = await student_service.get_students(
        search=search, is_active=is_active, skip=skip, limit=limit
    )

    return success_response(
        status_code=200,
        message="Students retrieved successfully",
        data=[student.model_dump(mode="json") for student in students],
    )
