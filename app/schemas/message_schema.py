from pydantic import BaseModel


class MessageCreate(BaseModel):
    content: str
    role: str
    conversation_id: int