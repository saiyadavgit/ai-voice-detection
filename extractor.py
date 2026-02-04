import re

def extract_data(message: str):
    upi_pattern = r"[a-zA-Z0-9.\-_]{2,}@[a-zA-Z]{2,}"
    links = re.findall(r"https?://\S+", message)

    upi_id = re.search(upi_pattern, message)

    return {
        "upi_id": upi_id.group() if upi_id else None,
        "phishing_links": links
    }