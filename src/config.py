from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    token: str

    logging_level: str
    logging_format: str

    spreadsheet_id: str

    @property
    def base_dir(self) -> Path:
        return Path(__file__).parent.parent

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
