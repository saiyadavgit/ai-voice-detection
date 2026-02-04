from fastapi import FastAPI
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="Agentic Honeypot API")
conversation_memory = {}

class MessageRequest(BaseModel):
    conversation_id: str
    message: str


class MessageResponse(BaseModel):
    conversation_id: str
    scam_detected: bool
    agent_activated: bool
    extracted_intelligence: Dict
    reply: str


@app.get("/")
def root():
    return {"status": "Agentic Honeypot API running"}


@app.post("/message", response_model=MessageResponse)
def receive_message(data: MessageRequest):

    msg = data.message.lower()

    scam_keywords = ["upi", "bank", "otp", "account", "verify", "link"]
    scam_detected = any(word in msg for word in scam_keywords)

    extracted = {}

    if "upi" in msg:
        extracted["upi_id"] = "detected"
    if "bank" in msg:
        extracted["bank_account"] = "detected"
    if "link" in msg:
        extracted["phishing_link"] = "detected"

    reply = (
        "I’m facing an issue with my account. Can you please explain step by step?"
        if scam_detected
        else
        "Okay, please continue."
    )

    return {
        "conversation_id": data.conversation_id,
        "scam_detected": scam_detected,
        "agent_activated": scam_detected,
        "extracted_intelligence": extracted,
        "reply": reply
    }