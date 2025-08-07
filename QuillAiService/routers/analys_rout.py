from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from schema.chat import ChatRequest, ChatResponse
from services.analysService import get_chat_response
from services.chat_memory import RAGEngine

router = APIRouter()
rag = RAGEngine()
chat_sessions = {}



@router.get("/health")
def health_check():
    return {"status": "ok", "message": "Service is running smoothly."}

@router.post("/chat", response_model=ChatResponse)
def chat_with_ai(chat_req: ChatRequest):
    try:
        ai_reply = get_chat_response(chat_req.message)
        return ChatResponse(response=ai_reply)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class AnalyzeRequest(BaseModel):
    personality: str
    content: str
    
@router.post("/aichat", response_model=ChatResponse)
def analyze(req: AnalyzeRequest):
    result = rag.analyze(personality_name=req.personality, content_to_analyze=req.content)
    return result