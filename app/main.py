from fastapi import FastAPI

from app.database import engine, Base
from app import models
from app.routes import router as todo_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Todo API",
    description="Todo REST API using FastAPI and PostgreSQL",
    version="1.0.0"
)

app.include_router(todo_router)


@app.get("/")
def home():
    return {"message": "Todo API is running"}