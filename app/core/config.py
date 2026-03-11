from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Patient Summarization API"
    app_env: str = "development"
    database_url: str = "postgresql://postgres:postgres@localhost:5432/patient_summarization"
    aws_region: str = "us-east-1"
    bedrock_model_id: str = "test-model"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()
