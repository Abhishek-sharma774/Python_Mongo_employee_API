from beanie import Document


class Student(Document):
    name: str
    age: int
    course: str
    email: str
    is_active: bool = True

    class Settings:
        name = "students"
