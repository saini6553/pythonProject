from fastapi import FastAPI
from app.routers.auth_router import router as auth_router
from app.routers.user_router import router as user_router
from app.routers.ai_router import router as ai_router
from app.routers.conversation_router import router as conversation_router
from app.routers.message_router import router as message_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(ai_router)
app.include_router(conversation_router)
app.include_router(message_router)

# create a login api that takes in a username and password and returns a token if the username and password are correct


@app.post("/login")
def login(username: str, password: str):
    if username == "admin" and password == "password":
        return {"token": "1234567890"}
    else:
        return {"error": "Invalid username or password"}




@app.get("/")
def home():
    return {
        "message": "AI Project Running"
    }
