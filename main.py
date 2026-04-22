from contextlib import asynccontextmanager
from database import create_tables, delete_tables
from fastapi import FastAPI
from router import router as tasks_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await delete_tables()
    print("database cleaned")
    await create_tables()
    print("database ready")
    yield
    print("Shutting down")


app = FastAPI(lifespan=lifespan)
app.include_router(tasks_router)




