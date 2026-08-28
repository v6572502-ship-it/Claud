from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    database_url: str = "postgresql+psycopg://postgres:postgres@db:5432/autohelper"
    llm_api_key: str | None = None
    llm_model: str = "claude-sonnet-5"

    class Config:
        env_file = ".env"


settings = Settings()
