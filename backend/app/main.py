from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="CyberGuardian AI Backend")

class Email(BaseModel):
    content: str

@app.post("/analyze-email")
def analyze_email(email: Email):
    return {"message": "Email received!", "content": email.content}
