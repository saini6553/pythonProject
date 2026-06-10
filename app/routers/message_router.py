from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.message_schema import (
    MessageCreate
)

from app.crud.message_crud import (
    create_message,
    get_messages
)

router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)


@router.post("/")
def create_message_api(
    message: MessageCreate,
    db: Session = Depends(get_db)
):

    return create_message(
        db,
        message.content,
        message.role,
        message.conversation_id
    )


@router.get("/{conversation_id}")
def get_messages_api(
    conversation_id: int,
    db: Session = Depends(get_db)
):

    return get_messages(
        db,
        conversation_id
    )