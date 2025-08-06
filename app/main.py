from fastapi import FastAPI
from pydantic import BaseModel
from transformers import pipeline

app = FastAPI(title="CyberGuardian AI Backend")

classifer = pipeline("text-classification")

class Email(BaseModel):
    content: str


    @app.post("/analyse-email")
    def analyze_email(email:Email):
        result = classifer(email.content)
        return {"content": email.content, "prediction": result}