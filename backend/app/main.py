from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Expense Dashboard API"
)

app.include_router(router)