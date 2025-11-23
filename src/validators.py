# validators.py
import re

def validate_roll(roll: str) -> bool:
    return bool(re.match(r"^[A-Za-z0-9\-]{2,20}$", roll))

def validate_name(name: str) -> bool:
    return len(name.strip()) >= 2

def validate_email(email: str) -> bool:
    if not email:
        return True
    return bool(re.match(r"^[^@]+@[^@]+\.[^@]+$", email))

def validate_phone(phone: str) -> bool:
    if not phone:
        return True
    return bool(re.match(r"^[0-9\-\+\s]{7,15}$", phone))

def validate_course_code(code: str) -> bool:
    return bool(re.match(r"^[A-Z0-9\-]{2,10}$", code))
