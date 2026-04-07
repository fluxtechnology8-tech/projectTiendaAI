import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings


BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent.parent
FRONTEND_DIR = PROJECT_DIR / "frontend"
ENV_FILE = BASE_DIR.parent / ".env"


class Settings(BaseSettings):
    DATABASE_PATH: str = "../database/dashboard.db"
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    OPENAI_API_KEY: str = ""
    OPENAI_BASE_URL: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"

    class Config:
        env_file = str(ENV_FILE)
        env_file_encoding = "utf-8"


def load_env_file(env_path: Path) -> None:
    if not env_path.exists():
        return

    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


load_env_file(ENV_FILE)

settings = Settings()


def resolve_path(path_value: str) -> Path:
    path = Path(path_value)
    if path.is_absolute():
        return path
    return (BASE_DIR / path).resolve()


DB_PATH = resolve_path(settings.DATABASE_PATH)
DB_PATH.parent.mkdir(parents=True, exist_ok=True)


def build_ai_client():
    from openai import OpenAI

    api_key = settings.OPENAI_API_KEY.strip()
    if not api_key or api_key == "tu-api-key-de-openai-aqui":
        return None

    client_kwargs: dict = {"api_key": api_key}
    base_url = settings.OPENAI_BASE_URL.strip()
    if base_url:
        client_kwargs["base_url"] = base_url
    elif api_key.startswith("gsk_"):
        client_kwargs["base_url"] = "https://api.groq.com/openai/v1"

    return OpenAI(**client_kwargs)


ai_client = build_ai_client()