from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Pet Rescue and Adoption Coordinator"
    app_mode: str = "local"
    data_file: Path = Path("data/bangalore_pet_rescue_data.json")
    elasticsearch_index: str = "bengaluru-pet-rescue"
    elasticsearch_url: str | None = None
    elasticsearch_api_key: str | None = None
    aws_region: str = "us-east-1"
    aws_default_region: str | None = Field(default=None, alias="AWS_DEFAULT_REGION")
    aws_access_key_id: str | None = Field(default=None, alias="AWS_ACCESS_KEY_ID")
    aws_secret_access_key: str | None = Field(default=None, alias="AWS_SECRET_ACCESS_KEY")
    aws_session_token: str | None = Field(default=None, alias="AWS_SESSION_TOKEN")
    bedrock_model_id: str = "anthropic.claude-3-5-sonnet-20241022-v2:0"
    enable_bedrock_summaries: bool = False

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        populate_by_name=True,
        extra="ignore",
    )

    @property
    def aws_runtime_region(self) -> str:
        return self.aws_default_region or self.aws_region


@lru_cache
def get_settings() -> Settings:
    return Settings()
