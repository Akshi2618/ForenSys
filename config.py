import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_HOST     = os.getenv("DB_HOST", "localhost")
    DB_PORT     = int(os.getenv("DB_PORT", 3306))
    DB_USER     = os.getenv("DB_USER", "root")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "")
    DB_NAME     = os.getenv("DB_NAME", "ForenSys_db")

    SECRET_KEY  = os.getenv("SECRET_KEY", "dev-secret-key")
    DEBUG       = os.getenv("FLASK_DEBUG", "1") == "1"

    POOL_NAME   = "forensys_pool"
    POOL_SIZE   = 5
