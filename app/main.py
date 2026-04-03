from fastapi import FastAPI
from tortoise.contrib.fastapi import register_tortoise

from app.core.config import TORTOISE_CONFIG, settings

app = FastAPI(title=settings.PROJECT_NAME)

@app.get("/health")
async def health_check():
    return {"status": "ok", "database": "connected"}

register_tortoise(
    app,
    config=TORTOISE_CONFIG,
    generate_schemas=False,
    add_exception_handlers=True,
)