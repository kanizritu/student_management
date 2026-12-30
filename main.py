from fastapi import FastAPI
from database import engine,Base
from model.student_model import Student
from model.course_model import Course
from controller.controller import router


app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(router)