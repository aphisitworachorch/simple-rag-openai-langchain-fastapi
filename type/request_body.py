from openai import BaseModel

# HTTP Request Body
# question: str
class RequestBody(BaseModel):
    question: str