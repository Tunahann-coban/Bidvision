from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# Bu dosya: Bidvision/backend/app/config.py
# parents[0] = app, parents[1] = backend, parents[2] = Bidvision (repo kökü)
ROOT_DIR = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    database_url: str
    jwt_secret: SecretStr = Field(min_length=32)
    cookie_secure: bool = True
    enable_docs: bool = False


settings = Settings()