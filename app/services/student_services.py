import re

from beanie import PydanticObjectId

from app.core.logger import logger
from app.models.student_model import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student_schema import StudentCreate, StudentUpdate


class DuplicateEmailError(Exception):
    pass


class NoUpdateDataError(Exception):
    pass


class StudentService:
    def __init__(self, repository: StudentRepository):
        self.repository = repository

    async def create_student(self, student_data: StudentCreate):
        existing_student = await self.repository.find_by_email(student_data.email)

        if existing_student:
            logger.warning("Student email already exists: %s", student_data.email)
            raise DuplicateEmailError("Email already exists")

        student = Student(**student_data.model_dump())

        await self.repository.create(student)

        logger.info("Student created successfully: %s", student.email)

        return student

    async def get_students(
        self,
        student_id: str | None = None,
        search: str | None = None,
        is_active: bool | None = None,
        skip: int = 0,
        limit: int = 10,
    ):
        query = {}

        logger.debug("Fetching students with search: %s", search)

        if student_id is not None:
            if not PydanticObjectId.is_valid(student_id):
                logger.warning("Invalid student ID provided: %s", student_id)
                raise ValueError("Invalid student ID")

            query["_id"] = PydanticObjectId(student_id)

        elif search:
            search = search.strip()

            search_conditions = [
                {"name": {"$regex": re.escape(search), "$options": "i"}},
                {"email": {"$regex": re.escape(search), "$options": "i"}},
                {"course": {"$regex": re.escape(search), "$options": "i"}},
            ]

            if search.isdigit():
                search_conditions.append({"age": int(search)})

            query["$or"] = search_conditions

        if is_active is not None:
            query["is_active"] = is_active

        logger.debug("MongoDB query: %s", query)
        logger.debug("Pagination skip: %s, limit: %s", skip, limit)

        students = await self.repository.find_all(query, skip, limit)

        logger.info("Students retrieved successfully. Count: %s", len(students))

        return students

    async def get_students_v1(
        self,
        name: str | None = None,
        email: str | None = None,
        course: str | None = None,
        age: int | None = None,
        is_active: bool | None = None,
        skip: int = 0,
        limit: int = 10,
    ):
        query = {}

        if name:
            query["name"] = {"$regex": name, "$options": "i"}

        if email:
            query["email"] = {"$regex": email, "$options": "i"}

        if course:
            query["course"] = {"$regex": course, "$options": "i"}

        if age is not None:
            query["age"] = age

        if is_active is not None:
            query["is_active"] = is_active

        students = await self.repository.find_all(query, skip, limit)

        logger.info("V1 students retrieved successfully. Count: %s", len(students))

        return students

    async def update_student(self, student_id: str, student_data: StudentUpdate):
        if not PydanticObjectId.is_valid(student_id):
            logger.warning("Invalid student ID for update: %s", student_id)
            raise ValueError("Invalid student ID")

        student = await self.repository.find_by_id(student_id)

        if student is None:
            logger.warning("Student not found for update: %s", student_id)
            return None

        update_data = student_data.model_dump(exclude_unset=True)

        if not update_data:
            logger.warning("No update data provided for student: %s", student_id)
            raise NoUpdateDataError("No fields provided for update")

        if update_data.get("email") is not None:
            existing_student = await self.repository.find_by_email(update_data["email"])

            if existing_student and existing_student.id != student.id:
                logger.warning(
                    "Email already exists during student update: %s",
                    update_data["email"],
                )
                raise DuplicateEmailError("Email already exists")

        try:
            await self.repository.update(student, update_data)
            logger.info("Student updated successfully: %s", student_id)
        except Exception:
            logger.exception("Failed to update student: %s", student_id)
            raise

        return student

    async def delete_student(self, student_id: str):
        if not PydanticObjectId.is_valid(student_id):
            logger.warning("Invalid student ID for deletion: %s", student_id)
            raise ValueError("Invalid student ID")

        student = await self.repository.find_by_id(student_id)

        if student is None:
            logger.warning("Student not found for deletion: %s", student_id)
            return None

        await self.repository.delete(student)

        logger.info("Student deleted successfully: %s", student_id)

        return student


student_repository = StudentRepository()
student_service = StudentService(student_repository)
