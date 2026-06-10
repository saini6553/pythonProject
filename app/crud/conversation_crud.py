from app.models.conversation_model import Conversation


def create_conversation(db, conversation, user_id):
    db_conversation = Conversation(
        title=conversation.title,
        user_id=user_id
    )
    db.add(db_conversation)
    db.commit()
    db.refresh(db_conversation)
    return db_conversation


def get_conversations(db, user_id):
    return db.query(Conversation).filter(
        Conversation.user_id == user_id
    ).all()