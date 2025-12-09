from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional, List
import uuid
from datetime import datetime
from sqlalchemy.orm import Session

from ..services.rag_service import get_rag_answer, get_rag_answer_from_highlighted
from ..models.chat_models import ChatMessage as DBChatMessage # Alias to avoid conflict with Pydantic model
from ..database.connection import get_db

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    session_id: uuid.UUID
    user_id: Optional[uuid.UUID] = None

class ChatHighlightedRequest(ChatRequest):
    highlighted_text: str

class ChatResponse(BaseModel):
    answer: str
    sources: List[str] = []
    is_highlighted_context_answer: bool = False

class ChatMessage(BaseModel):
    id: uuid.UUID
    session_id: uuid.UUID
    user_id: Optional[uuid.UUID] = None
    type: str # "user" or "bot"
    message: str
    timestamp: datetime

    class Config:
        from_attributes = True


async def save_chat_message(db: Session, session_id: uuid.UUID, user_id: Optional[uuid.UUID], message_type: str, message_text: str):
    db_chat_message = DBChatMessage(
        id=uuid.uuid4(),
        session_id=session_id,
        user_id=user_id,
        type=message_type,
        message=message_text,
        timestamp=datetime.utcnow()
    )
    db.add(db_chat_message)
    db.commit()
    db.refresh(db_chat_message)
    return db_chat_message

@router.post("/ask", response_model=ChatResponse)
async def ask_chatbot(request: ChatRequest, db: Session = Depends(get_db)):
    await save_chat_message(db, request.session_id, request.user_id, "user", request.question)
    
    answer, sources = await get_rag_answer(request.question, request.session_id, request.user_id)
    
    await save_chat_message(db, request.session_id, request.user_id, "bot", answer)
    
    return ChatResponse(answer=answer, sources=sources)

@router.post("/ask-highlighted", response_model=ChatResponse)
async def ask_chatbot_highlighted(request: ChatHighlightedRequest, db: Session = Depends(get_db)):
    await save_chat_message(db, request.session_id, request.user_id, "user", request.question)

    answer, sources = await get_rag_answer_from_highlighted(
        request.question, request.highlighted_text, request.session_id, request.user_id
    )

    await save_chat_message(db, request.session_id, request.user_id, "bot", answer)
    
    return ChatResponse(answer=answer, sources=sources, is_highlighted_context_answer=True)

@router.get("/history", response_model=List[ChatMessage])
async def get_chat_history(session_id: uuid.UUID, user_id: Optional[uuid.UUID] = None, db: Session = Depends(get_db)):
    query = db.query(DBChatMessage).filter(DBChatMessage.session_id == session_id)
    if user_id:
        query = query.filter(DBChatMessage.user_id == user_id)
    
    history = query.order_by(DBChatMessage.timestamp).all()
    return [ChatMessage.from_orm(msg) for msg in history]
