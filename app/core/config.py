import os

from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Restaurent API"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgres://user:postgrespass@localhost:5432/restaurent_db")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "secret_key_resto")
    ALGORITHM: str = "HS256"

settings = Settings()

TORTOISE_CONFIG = {
    "connections": {"default": settings.DATABASE_URL},
    "apps": {
        "models": {
            "models": ["app.models", "aerich.models"],
            "default_connection": "default",
        },
    },
}