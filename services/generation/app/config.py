from pathlib import Path

from pydantic_settings import BaseSettings


def _find_env() -> str:
    p = Path(__file__).resolve()
    for parent in p.parents:
        candidate = parent / ".env"
        if candidate.is_file():
            return str(candidate)
    return ".env"

_ENV_FILE = _find_env()


class Settings(BaseSettings):
    SERVICE_NAME: str = "generation-service"
    HOST: str = "0.0.0.0"
    PORT: int = 8006

    GROQ_API_KEY: str = ""
    GROQ_BASE_URL: str = "https://api.groq.com/openai/v1"
    GENERATION_MODEL: str = "llama3-70b-8192"

    TEMPERATURE: float = 0.7
    TOP_P: float = 0.7
    MAX_TOKENS: int = 1000

    LOG_LEVEL: str = "INFO"

    model_config = {"env_file": str(_ENV_FILE), "extra": "ignore"}


settings = Settings()
