from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.responses import StreamingResponse
import asyncio

from app.database.dependencies import get_db
from app.utils.oauth2 import get_current_user
from app.models.user_model import User

from app.schemas.message_schema import MessageCreate

from app.crud.message_crud import (
    create_message,
    get_messages,
    create_ai_message
)

from app.crud.conversation_crud import get_conversations, create_conversation

from app.services.openai_service import get_ai_response


router = APIRouter(
    prefix="/messages",
    tags=["Messages"]
)


@router.post("/")
def create_message_api(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    conversation = None

    for conv in get_conversations(db, current_user.id):
        if conv.id == message.conversation_id:
            conversation = conv
            break

    if not conversation:
        raise HTTPException(
            status_code=403,
            detail="Not allowed to access this conversation"
        )

    return create_message(
        db,
        message.content,
        message.role,
        message.conversation_id
    )


# =====================================================
# CHAT (NORMAL)
# =====================================================
@router.post("/chat")
def chat_with_ai(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # 1. conversation
    conversation = None

    if message.conversation_id:
        for conv in get_conversations(db, current_user.id):
            if conv.id == message.conversation_id:
                conversation = conv
                break

        if not conversation:
            raise HTTPException(
                status_code=403,
                detail="Not allowed"
            )

    else:
        conversation = create_conversation(
            db,
            message.content[:30],
            current_user.id
        )

    # 2. save user message
    user_msg = create_message(
        db,
        message.content,
        "user",
        conversation.id
    )

    # 3. history
    history = get_messages(db, conversation.id)

    formatted_history = ""

    for msg in history:
        formatted_history += f"{msg.role}: {msg.content}\n"

    formatted_history += f"user: {message.content}\nassistant:"

    # 4. AI response
    ai_reply = get_ai_response(formatted_history)

    # 5. save AI message
    ai_msg = create_ai_message(
        db,
        ai_reply,
        conversation.id
    )

    return {
        "conversation_id": conversation.id,
        "user": user_msg.content,
        "assistant": ai_msg.content
    }


# =====================================================
# CHAT (STREAMING)
# =====================================================
@router.post("/chat/stream")
def chat_with_ai_stream(
    message: MessageCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # 1. get conversation
    conversation = None

    for conv in get_conversations(db, current_user.id):
        if conv.id == message.conversation_id:
            conversation = conv
            break

    if not conversation:
        raise HTTPException(
            status_code=403,
            detail="Not allowed"
        )

    # 2. save user message
    create_message(
        db,
        message.content,
        "user",
        conversation.id
    )

    # 3. history
    history = get_messages(db, conversation.id)

    formatted_history = ""

    for msg in history:
        formatted_history += f"{msg.role}: {msg.content}\n"

    formatted_history += f"user: {message.content}\nassistant:"

    # =====================================================
    # STREAM GENERATOR
    # =====================================================
    async def generate():
        ai_reply = get_ai_response(formatted_history)

        words = ai_reply.split()
        full_text = ""

        for word in words:
            full_text += word + " "
            yield word + " "
            await asyncio.sleep(0.05)

        # save final AI response
        create_ai_message(
            db,
            full_text.strip(),
            conversation.id
        )

    return StreamingResponse(generate(), media_type="text/plain")


# =====================================================
# GET MESSAGES (SECURED)
# =====================================================
@router.get("/conversation/{conversation_id}")
def get_messages_api(
    conversation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    conversation = None

    for conv in get_conversations(db, current_user.id):
        if conv.id == conversation_id:
            conversation = conv
            break

    if not conversation:
        raise HTTPException(
            status_code=403,
            detail="Not allowed to access this conversation"
        )

    return get_messages(db, conversation_id)