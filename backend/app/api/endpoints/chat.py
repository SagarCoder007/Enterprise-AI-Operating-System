from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.database.session import get_db
from app.models.chat import ChatHistory
from app.schemas.chat import ChatHistoryResponse

router = APIRouter()

@router.get("/history", response_model=List[ChatHistoryResponse])
def get_chat_history(db: Session = Depends(get_db)):
    """
    Retrieve all chat history.
    """
    history = db.query(ChatHistory).order_by(ChatHistory.timestamp.asc()).all()
    return history
