from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:password@localhost/finance"
    # Add other settings here in the future

    class Config:
        env_file = ".env"

settings = Settings()
