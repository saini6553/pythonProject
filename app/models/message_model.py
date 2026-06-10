from sqlalchemy import Column, Integer, Text, ForeignKey
from sqlalchemy.orm import relationship

from app.database.base import Base


class Message(Base):

    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)

    content = Column(Text, nullable=False)
    role = Column(Text, nullable=False)  # user / assistant

    conversation_id = Column(Integer, ForeignKey("conversations.id"))

    # Relationship
    conversation = relationship("Conversation", back_populates="messages")
