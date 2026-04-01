from fastapi import FastAPI
from llm_service import generate_email

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI Email Generator Running"}

@app.post("/generate-email")
def create_email(purpose: str, tone: str, details: str):

    email = generate_email(purpose, tone, details)

    return {
        "purpose": purpose,
        "tone": tone,
        "generated_email": email
    }