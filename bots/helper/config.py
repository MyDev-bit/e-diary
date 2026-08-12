from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

env_path = Path(__file__).parent.parent.parent


class Settings(BaseSettings):
    SECOND_BOT_TOKEN: str

    model_config = SettingsConfigDict(env_file=env_path / ".env", extra="ignore")


settings = Settings()

