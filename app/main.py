
from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.database.connection import connect_database, client

from app.routes.v1.student_routes import router as v1_router
from app.routes.v2.student_routes import router as v2_router
from app.routes.student_routes import router as common_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await connect_database()

    yield

    await client.close()
    print("MongoDB Connection Closed")


app = FastAPI(
    title="Student Management API",
    description="Student Management API using FastAPI and MongoDB",
    version="1.0.0",
    lifespan=lifespan
)


app.include_router(v1_router, prefix="/api/v1")
app.include_router(common_router, prefix="/api/v1")

app.include_router(v2_router, prefix="/api/v2")
app.include_router(common_router, prefix="/api/v2")


@app.get("/")
async def home():
    return {"message": "Welcome to Student Management API"}
