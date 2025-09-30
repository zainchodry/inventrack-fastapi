from pydantic_settings import BaseSettings
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, ".env")


class Settings(BaseSettings):
    SQLALCHEMY_DATABASE_URI: str   # fixed spelling
    SECRET_KEY: str
    ALGORITHM: str                 # fixed spelling

    class Config:
        env_file = ENV_PATH
        env_file_encoding = "utf-8"


settings = Settings()
