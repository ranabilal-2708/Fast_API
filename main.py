
from fastapi import FastAPI
from app.database import engine, Base
from app import models
models.Base.metadata.create_all(bind=engine)

app = FastAPI (title="Task Manager Api")

@app.get("/")
def home():
    return "welcome"