from fastapi import APIRouter

from app.schemas.ai_schema import ChatRequest
from app.services.ai_service import chat_with_ai

router = APIRouter(
    prefix="/ai",
    tags=["AI"]
)


@router.post("/chat")
def chat(
    request: ChatRequest
):
    response = chat_with_ai(
        request.prompt
    )

    return {
        "response": response
    }