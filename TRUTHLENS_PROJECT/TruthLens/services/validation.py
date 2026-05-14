import re

def validate_email(email: str) -> bool:
    if not email:
        return False
    email = email.strip().lower()
    return bool(re.match(r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$", email))

def validate_password(password: str) -> tuple[bool, str]:
    if not password:
        return False, "Password required"
    if len(password) < 6:
        return False, "Password must be at least 6 chars"
    if len(password) > 64:
        return False, "Password too long"
    return True, "OK"

def validate_text_payload(text: str) -> tuple[bool, str]:
    if not text:
        return False, "Text is empty"
    t = text.strip()
    if len(t) < 20:
        return False, "Paste at least 2-3 lines"
    if len(t) > 20000:
        return False, "Text too long"
    return True, "OK"
