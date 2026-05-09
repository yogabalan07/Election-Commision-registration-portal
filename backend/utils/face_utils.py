"""Face capture & encoding helpers.

Uses face_recognition (dlib) when available. The frontend sends a base64
image; the backend decodes it, detects a face and returns a 128-d encoding
serialized as bytes for BLOB storage.
"""
import base64
import io
import numpy as np

try:
    import face_recognition
    from PIL import Image
    HAS_FR = True
except Exception:
    HAS_FR = False


def decode_base64_image(data_url: str) -> bytes:
    if "," in data_url:
        data_url = data_url.split(",", 1)[1]
    return base64.b64decode(data_url)


def generate_encoding(image_bytes: bytes):
    """Return (encoding_bytes, image_bytes) or (None, image_bytes)."""
    if not HAS_FR:
        return None, image_bytes
    img = face_recognition.load_image_file(io.BytesIO(image_bytes))
    encs = face_recognition.face_encodings(img)
    if not encs:
        return None, image_bytes
    return encs[0].astype(np.float32).tobytes(), image_bytes


def encoding_distance(a: bytes, b: bytes) -> float:
    va = np.frombuffer(a, dtype=np.float32)
    vb = np.frombuffer(b, dtype=np.float32)
    return float(np.linalg.norm(va - vb))
