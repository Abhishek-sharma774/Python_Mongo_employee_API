
from beanie import init_beanie
from pymongo import AsyncMongoClient

from app.core.config import settings
from app.models.student_model import Student


client = AsyncMongoClient(settings.MONGODB_URL)


async def connect_database():
    database = client[settings.DATABASE_NAME]

    await init_beanie(
        database=database,
        document_models=[Student]
    )

    print("MongoDB Connected Successfully!")
