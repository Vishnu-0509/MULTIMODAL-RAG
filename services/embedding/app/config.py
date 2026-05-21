from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Service identity
    SERVICE_NAME: str = "embedding-service"
    HOST: str = "0.0.0.0"
    PORT: int = 8003

    # Hugging Face Embeddings
    HF_API_KEY: str = ""
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_BASE_URL: str = "https://router.huggingface.co/hf-inference/models"
    EMBEDDING_BATCH_SIZE: int = 32
    EMBEDDING_DIM: int = 384

    # Keep these for backward compatibility (used by routes/models)
    NVIDIA_API_KEY: str = ""
    NVIDIA_BASE_URL: str = ""

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_DIR: str = "./logs"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()