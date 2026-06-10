from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "AI Workspace Assistant Backend Running"}
