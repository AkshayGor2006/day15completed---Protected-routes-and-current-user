from fastapi import FastAPI

from app.database import engine
from app.models.user_model import Base
from app.routers.auth_router import router as auth_router
from app.routers.user_router import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Day 13 Auth API")

app.include_router(user_router)
app.include_router(auth_router)


@app.get("/")
def home():
    return {"message": "Backend Running"}
