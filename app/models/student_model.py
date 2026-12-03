from beanie import Document
from pydantic import Field
from typing import Optional

class Student(Document):
    name: str
    age: int
    course: str
    email: str
    is_active: bool = True

    class Settings:
        name = "students"