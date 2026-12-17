
from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.sessions import get_db

app = FastAPI(
    title="DevBoard API",
    description="Project and Task Management API",
    version="1.0.0"
)


@app.get("/")
def homepage():
    return {"message": "Welcome to DevBoard API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/db-check")
def database_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {
        "database": "connected",
        "status": "healthy"
    }
