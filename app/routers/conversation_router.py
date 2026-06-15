from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.db import get_db
from app.schemas.conversation_schema import ConversationCreate
from app.crud.conversation_crud import create_conversation, get_conversations

from app.utils.oauth2 import get_current_user   # 👈 IMPORTANT

router = APIRouter(prefix="/conversations", tags=["Conversations"])


@router.post("/")
def create_new_conversation(
    conversation: ConversationCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)   # 👈 JWT USER
):
    return create_conversation(db, conversation, current_user.id)


@router.get("/")
def fetch_conversations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return get_conversations(db, current_user.id)


