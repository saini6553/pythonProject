from app.models.message_model import Message


def create_message(
    db,
    content,
    role,
    conversation_id
):
    message = Message(
        content=content,
        role=role,
        conversation_id=conversation_id
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message

def create_ai_message(db, content, conversation_id):
    message = Message(
        content=content,
        role="assistant",
        conversation_id=conversation_id
    )

    db.add(message)
    db.commit()
    db.refresh(message)

    return message


def get_messages(db, conversation_id):
    return db.query(Message).filter(
        Message.conversation_id == conversation_id
    ).order_by(Message.id.asc()).all()