# schemas.py
from pydantic import BaseModel

class PromptIn(BaseModel):
    text: str

class PromptOut(BaseModel):
    status: str
    message: str
    llm_response: str | None = None
