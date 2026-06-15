from app.models.conversation_model import Conversation


def create_conversation(db, title: str, user_id: int):
    new_conversation = Conversation(
        title=title,
        user_id=user_id
    )

    db.add(new_conversation)
    db.commit()
    db.refresh(new_conversation)

    return new_conversation


def get_conversations(db, user_id: int):
    return db.query(Conversation).filter(
        Conversation.user_id == user_id
    ).all()