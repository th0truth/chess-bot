from typing import Optional

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore"
    )

    CHESS_PROFILE_DIR: Optional[str] = None
    STOCKFISH_ENGINE_PATH: Optional[str] = None
    MAIA3_ENGINE_PATH: Optional[str] = None

settings = Settings()
