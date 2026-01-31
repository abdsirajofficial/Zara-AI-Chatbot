from pydantic_settings import BaseSettings
from typing import Optional
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Settings(BaseSettings):
    APP_NAME: str = "Zara's AI Chatbot"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api/v1"
    
    # AI Provider: "gemini" or "groq"
    AI_PROVIDER: str = os.getenv("AI_PROVIDER", "groq")
    
    # API Keys
    GEMINI_API_KEY: Optional[str] = os.getenv("GEMINI_API_KEY")
    GROQ_API_KEY: Optional[str] = os.getenv("GROQ_API_KEY")
    
    # Server settings
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # Default AI Model
    # Groq models (FREE, ultra-fast):
    #   - llama-3.3-70b-versatile (recommended)
    #   - llama-3.1-70b-versatile
    #   - mixtral-8x7b-32768
    # Gemini models (FREE):
    #   - gemini-1.5-flash-latest
    #   - gemini-1.5-pro-latest
    DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "llama-3.3-70b-versatile")
    
    class Config:
        case_sensitive = True


settings = Settings()
