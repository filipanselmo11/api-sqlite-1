from fastapi import FastAPI
from database import Base, engine
from routers import users_routers
from models import users_model

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI + SQLite + Views (SOLID)")
app.include_router(users_routers.router)