from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


class DBSettings(BaseSettings):
  database_url: str

  model_config = SettingsConfigDict(
    env_file=".env",
    extra="ignore"
  )

db_settings = DBSettings()


engine = create_engine(db_settings.database_url)
session_local = sessionmaker(bind=engine)

def get_db():
  with session_local() as session:
    yield session
