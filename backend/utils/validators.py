import re


def is_valid_aadhaar(value: str) -> bool:
    return bool(re.fullmatch(r"\d{12}", value or ""))


def is_valid_phone(value: str) -> bool:
    return bool(re.fullmatch(r"[6-9]\d{9}", value or ""))


def is_valid_email(value: str) -> bool:
    if not value:
        return True
    return bool(re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", value))


def is_valid_age(age) -> bool:
    try:
        return 18 <= int(age) <= 120
    except (TypeError, ValueError):
        return False
