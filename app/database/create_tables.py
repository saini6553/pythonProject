from app.database.db import engine
from app.database.base import Base

# Import all models here
from app.models.user_model import User
from app.models.conversation_model import Conversation
from app.models.message_model import Message

Base.metadata.create_all(bind=engine)

print("Tables Created Successfully")