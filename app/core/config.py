from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME:str = "ADDRESS_BOOK"
    APP_ENV:str="development"
    DATABASE_URL:str="sqlite:///address.db"
    LOG_LEVEL:str="INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()