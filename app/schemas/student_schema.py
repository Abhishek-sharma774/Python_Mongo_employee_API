from pydantic import BaseModel, EmailStr, Field


class StudentCreate(BaseModel):
    name: str
    age: int = Field(gt=0, lt=100)
    course: str
    email: EmailStr


class StudentUpdate(BaseModel):
    name: str | None = None
    age: int | None = Field(default=None, gt=0, lt=100)
    course: str | None = None
    email: EmailStr | None = None
    is_active: bool | None = None
