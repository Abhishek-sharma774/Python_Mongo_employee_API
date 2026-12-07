from app.models.student_model import Student


class StudentRepository:
    async def create(self, student):
        await student.insert()
        return student

    async def find_by_email(self, email):
        return await Student.find_one(Student.email == email)

    async def find_by_id(self, student_id):
        return await Student.get(student_id)

    async def find_all(self, query, skip=0, limit=10):
        return await Student.find(query).skip(skip).limit(limit).to_list()

    async def update(self, student, update_data):
        await student.set(update_data)
        return student

    async def delete(self, student):
        await student.delete()
        return student
