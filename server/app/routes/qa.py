from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel
from typing import List, Optional
from app.service.gemini_service import GeminiService
from app.service.groq_service import GroqService
from app.core.config import settings
from fastapi.responses import StreamingResponse

router = APIRouter()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]
    model: Optional[str] = None
    temperature: Optional[float] = 0.7
    stream: Optional[bool] = False


class ChatResponse(BaseModel):
    response: str


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    x_api_key: Optional[str] = Header(None, alias="X-API-Key")
):
    """
    Chat with AI (Groq or Gemini)
    Supports both Groq (open-source models) and Gemini
    """
    # Determine which AI provider to use
    provider = settings.AI_PROVIDER.lower()
    model = request.model or settings.DEFAULT_MODEL
    
    # Get appropriate API key
    if provider == "groq":
        api_key = x_api_key or settings.GROQ_API_KEY
        if not api_key:
            raise HTTPException(
                status_code=401, 
                detail="Groq API key required. Get free key at: https://console.groq.com/keys"
            )
        service = GroqService(api_key=api_key)
    else:  # gemini
        api_key = x_api_key or settings.GEMINI_API_KEY
        if not api_key:
            raise HTTPException(
                status_code=401, 
                detail="Gemini API key required. Get free key at: https://aistudio.google.com/apikey"
            )
        service = GeminiService(api_key=api_key)
    
    try:
        messages_dict = [msg.dict() for msg in request.messages]
        
        if request.stream:
            async def generate():
                async for chunk in service.stream_chat_completion(
                    messages=messages_dict,
                    model=model,
                    temperature=request.temperature
                ):
                    yield chunk
            
            return StreamingResponse(generate(), media_type="text/plain")
        else:
            response = await service.chat_completion(
                messages=messages_dict,
                model=model,
                temperature=request.temperature
            )
            return ChatResponse(response=response)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "provider": settings.AI_PROVIDER,
        "model": settings.DEFAULT_MODEL
    }
