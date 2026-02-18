from typing import List
from pydantic import BaseModel

class Feedback(BaseModel):
    name: str
    message: str

feedbacks: List[Feedback] = []