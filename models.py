from pydantic import BaseModel

# Задание 1.4
class User(BaseModel):
    name: str
    id: int

