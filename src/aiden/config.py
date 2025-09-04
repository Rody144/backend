from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, AnyHttpUrl

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="AIDEN_", case_sensitive=False)

    env: str = Field(default="dev", description="Environment name: dev/stage/prod")
    debug: bool = Field(default=True)
    service_name: str = Field(default="aiden")
    log_level: str = Field(default="INFO")
    # مثال إعداد خارجي
    external_api_base: AnyHttpUrl = "https://example.com/api"

settings = Settings()