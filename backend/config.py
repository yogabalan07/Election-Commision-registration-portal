import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret")
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "dev-jwt-secret")
    JWT_ACCESS_TOKEN_EXPIRES = int(os.getenv("JWT_ACCESS_TOKEN_EXPIRES", 3600))
    DATABASE_PATH = os.getenv("DATABASE_PATH", "instance/master_database.db")
    UPLOAD_FOLDER = "instance/uploads"
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
