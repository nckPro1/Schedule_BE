from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from schemas.schemas import ChatRequest, ChatResponse

router = APIRouter()


@router.post("", response_model=ChatResponse)
def chat(chat_data: ChatRequest, db: Session = Depends(get_db)):
    # TODO: Implement Gemini chat
    return ChatResponse(
        reply="Chức năng chat đang phát triển",
        action=None,
        action_data=None
    )
