from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DISCORD_TOKEN: str = "my-secret-token"
    STREAM_URL: str = "https://stream.7000fm.gr/radio/8000/radio.mp3"
    PREFIX: str = "!"
    LIB_OPUS_PATH: str = "/opt/homebrew/opt/opus/lib/libopus.dylib"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache()
def get_settings() -> Settings:
    return Settings()
