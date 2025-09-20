


import os
from functools import lru_cache
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Gemini configs
    gemini_api_key: str | None = os.getenv("GEMINI_API_KEY")
    gemini_llm_model: str | None = os.getenv("GEMINI_LLM_MODEL", "gemini-1.5-flash")

    # Pinecone configs
    pinecone_api_key: str | None = os.getenv("PINECONE_API_KEY")
    pinecone_environment: str | None = os.getenv("PINECONE_ENVIRONMENT")
    pinecone_index: str | None = os.getenv("PINECONE_INDEX")

    # Retrieval + server configs
    max_retrieval_chunks: int = int(os.getenv("MAX_RETRIEVAL_CHUNKS", "5"))
    chunk_size: int = int(os.getenv("CHUNK_SIZE", "500"))
    chunk_overlap: int = int(os.getenv("CHUNK_OVERLAP", "50"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    backend_host: str = os.getenv("BACKEND_HOST", "0.0.0.0")
    backend_port: int = int(os.getenv("BACKEND_PORT", "8000"))
    app_secret_key: str = os.getenv("APP_SECRET_KEY", "supersecretkey123")

    allowed_origins: list[str] = ["*"]

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache(maxsize=1)
def get_settings() -> "Settings":
    return Settings()


settings = get_settings()
