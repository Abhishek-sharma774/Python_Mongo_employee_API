
import re

from beanie import PydanticObjectId

from app.models.student_model import Student
from app.schemas.student_schema import StudentCreate, StudentUpdate


class DuplicateEmailError(Exception):
    pass


class NoUpdateDataError(Exception):
    pass


async def create_student(student_data: StudentCreate):
    existing_student = await Student.find_one(
        Student.email == student_data.email
    )

    if existing_student:
        raise DuplicateEmailError("Email already exists")

    student = Student(**student_data.model_dump())
    await student.insert()

    return student



async def get_students(
    student_id: str | None = None,
    search: str | None = None,
    is_active: bool | None = None,
    skip: int = 0,
    limit: int = 10
):
    query = {}

    if student_id is not None:
        if not PydanticObjectId.is_valid(student_id):
            raise ValueError("Invalid student ID")

        query["_id"] = PydanticObjectId(student_id)

    elif search:
        search = search.strip()

        search_conditions = [
            {
                "name": {
                    "$regex": re.escape(search),
                    "$options": "i"
                }
            },
            {
                "email": {
                    "$regex": re.escape(search),
                    "$options": "i"
                }
            },
            {
                "course": {
                    "$regex": re.escape(search),
                    "$options": "i"
                }
            }
        ]

        if search.isdigit():
            search_conditions.append({
                "age": int(search)
            })

        query["$or"] = search_conditions

    if is_active is not None:
        query["is_active"] = is_active

    students = await Student.find(query).skip(skip).limit(limit).to_list()

    return students



async def get_students_v1(
    name: str | None = None,
    email: str | None = None,
    course: str | None = None,
    age: int | None = None,
    is_active: bool | None = None,
    skip: int = 0,
    limit: int = 10
):
    query = {}

    if name:
        query["name"] = {
            "$regex": name,
            "$options": "i"
        }

    if email:
        query["email"] = {
            "$regex": email,
            "$options": "i"
        }

    if course:
        query["course"] = {
            "$regex": course,
            "$options": "i"
        }

    if age is not None:
        query["age"] = age

    if is_active is not None:
        query["is_active"] = is_active

    students = await Student.find(query).skip(skip).limit(limit).to_list()

    return students


async def update_student(student_id: str, student_data: StudentUpdate):
    if not PydanticObjectId.is_valid(student_id):
        raise ValueError("Invalid student ID")

    student = await Student.get(student_id)

    if student is None:
        return None

    update_data = student_data.model_dump(exclude_unset=True)

    if not update_data:
        raise NoUpdateDataError("No fields provided for update")

    if update_data.get("email") is not None:
        existing_student = await Student.find_one(
            Student.email == update_data["email"]
        )

        if existing_student and existing_student.id != student.id:
            raise DuplicateEmailError("Email already exists")

    await student.set(update_data)

    return student


async def delete_student(student_id: str):
    if not PydanticObjectId.is_valid(student_id):
        raise ValueError("Invalid student ID")

    student = await Student.get(student_id)

    if student is None:
        return None

    await student.delete()

    return student
