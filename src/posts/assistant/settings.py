from pydantic_settings import BaseSettings, SettingsConfigDict


class ModelEnvConfig(BaseSettings):
  provider: str
  name: str

  model_config = SettingsConfigDict(
    env_file=".env",
    env_file_encoding="utf-8",
    extra="ignore",
  )


model_settings = ModelEnvConfig()
