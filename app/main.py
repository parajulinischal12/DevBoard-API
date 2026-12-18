from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.init_db import create_tables
from app.routers import user


@asynccontextmanager
async def lifespan(app: FastAPI):
  create_tables()
  yield


app = FastAPI(
    title="DevBoard API",
    description="Project and Task Management API",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(user.router)

@app.get("/")
def homepage():
    return {"message": "Welcome to DevBoard API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}