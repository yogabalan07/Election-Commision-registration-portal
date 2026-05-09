import hashlib
import bcrypt


def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(password.encode(), hashed.encode())
    except Exception:
        # fallback for legacy SHA-256 hashes
        return hashlib.sha256(password.encode()).hexdigest() == hashed


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()
