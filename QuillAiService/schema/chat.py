from pydantic import BaseModel
from typing import Optional

# class ChatRequest(BaseModel):
#     message: str

# class ChatResponse(BaseModel):
#     response: str
class ChatRequest(BaseModel):
    session_id: str
    user_input: str
    content_chunk: Optional[str] = None

class ChatResponse(BaseModel):
    personality: str
    system_prompt: str
    input_text: str
    answer: str