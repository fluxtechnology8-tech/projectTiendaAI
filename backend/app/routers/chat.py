from fastapi import APIRouter
from app.schemas.chat import ChatMessage
from app.services.ai_service import chat_with_ai

router = APIRouter(prefix="/api/chat", tags=["Chat"])


@router.post("")
async def chat(message: ChatMessage):
    result = chat_with_ai(message.message, message.context)
    return result