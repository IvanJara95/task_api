from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal
 
class Settings(BaseSettings):
    database_url: str
    app_name: str = "FastAPI_Production"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = "INFO"
 
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_prefix="",
        extra="ignore",
    )
 
settings = Settings()