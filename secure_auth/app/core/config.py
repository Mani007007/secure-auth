from pydantic_settings import BaseSettings, SettingsConfigDict

print("Manikandan")
class Settings(BaseSettings):
    APP_NAME: str = "Security Auth"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    ENV: str = "development"

    DATABASE_URL: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
            