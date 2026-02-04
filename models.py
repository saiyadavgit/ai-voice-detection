from pydantic import BaseModel
from typing import Optional, List

class MessageRequest(BaseModel):
    conversation_id: str
    message: str

class MessageResponse(BaseModel):
    conversation_id: str
    scam_detected: bool
    agent_activated: bool
    reply: str
    extracted_intelligence: dict