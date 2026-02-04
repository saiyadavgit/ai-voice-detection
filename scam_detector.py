from config import SCAM_KEYWORDS

def detect_scam(message: str) -> bool:
    message = message.lower()
    return any(keyword in message for keyword in SCAM_KEYWORDS)