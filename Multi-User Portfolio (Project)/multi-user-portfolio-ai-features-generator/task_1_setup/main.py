from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from slowapi import Limiter
from slowapi.util import get_remote_address
from loguru import logger
import sys
import os
from dotenv import load_dotenv
from pydantic_settings import BaseSettings
from functools import lru_cache

# ====================== SETTINGS ======================
class Settings(BaseSettings):
    XAI_API_KEY: str
    MONGODB_URI: str = None
    JWT_SECRET: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    ENVIRONMENT: str = "development"
    HOST: str = "0.0.0.0"
    PORT: int = 8001
    CLIENT_URL: str = "http://localhost:3000"
    AI_MAX_REQUESTS: int = 10
    AI_WINDOW_MINUTES: int = 60
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = 'utf-8'


@lru_cache()
def get_settings() -> Settings:
    return Settings()


# ====================== INITIALIZATION ======================
load_dotenv()
settings = get_settings()

logger.remove()
logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{module}</cyan> - <level>{message}</level>",
    level=settings.LOG_LEVEL
)

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Ayesha AI - Portfolio Content Generator",
    description="AI Content Generation Module (Bio & Project Description)",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.state.limiter = limiter

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.CLIENT_URL],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Aasiyah AI Content Generator",
        "developer": "Aasiyah - AI Developer 2",
        "version": "1.0.0",
        "ai_model": "Grok-4 (xAI)"
    }

if __name__ == "__main__":
    import uvicorn
    logger.info("🚀 Starting Aasiyah AI Service...")
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.ENVIRONMENT == "development"
    )