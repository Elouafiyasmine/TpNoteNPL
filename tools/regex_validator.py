import re

EMAIL_RE = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")
PHONE_MA_RE = re.compile(r"^(?:\+212|0)(?:[5-7]\d{8})$")  # Maroc (simple)

def validate_email_tool(email: str) -> dict:
    ok = bool(EMAIL_RE.match(email.strip()))
    return {"valid": ok, "email": email}

def validate_phone_tool(phone: str) -> dict:
    p = phone.replace(" ", "").strip()
    ok = bool(PHONE_MA_RE.match(p))
    return {"valid": ok, "phone": phone}
