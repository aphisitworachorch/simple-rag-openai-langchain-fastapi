from openai import BaseModel


class RequestBody(BaseModel):
    question: str