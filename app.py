from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field, field_validator
import models
import feedback_data
from typing import Optional, List

# Задание 1.1
application = FastAPI()

# Задание 1.2
@application.get("/")
async def root():
    return FileResponse("index.html")

# Задание 1.3
class Numbers(BaseModel):
    num1: float
    num2: float

@application.post("/calculate")
async def calculate(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}

# Задание 1.4
@application.get("/users")
async def get_user():
    user = models.User(name="Иван Иванов", id=1)
    return user

# Задание 1.5
class UserAge(BaseModel):
    name: str
    age: int

@application.post("/user")
async def check_user_age(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# Задание 2.1
class Feedback(BaseModel):
    name: str
    message: str

@application.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedback_data.feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# Задание 2.2
class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)
    
    @field_validator('message')
    def check_forbidden_words(cls, v):
        forbidden_words = ["крингк", "рофл", "вайб"]
        v_lower = v.lower()
        for word in forbidden_words:
            if word in v_lower:
                raise ValueError("Использование недопустимых слов")
        return v

@application.post("/feedback/v2")
async def create_feedback_validated(feedback: FeedbackValidated):
    feedback_data.feedbacks.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

@application.get("/feedbacks")
async def get_all_feedbacks():
    return feedback_data.feedbacks