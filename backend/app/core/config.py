from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Executive OS Agent"
    environment: str = "development"
    api_v1_prefix: str = "/api/v1"

    postgres_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/executive_os"
    redis_url: str = "redis://redis:6379/0"
    chroma_persist_dir: str = "./chroma_data"

    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"

    jwt_secret_key: str = "replace-me"
    jwt_algorithm: str = "HS256"
    jwt_exp_minutes: int = 60

    encryption_key: str = "replace-with-32-byte-urlsafe-base64-key"

    google_client_id: str = ""
    google_client_secret: str = ""
    google_redirect_uri: str = ""

    plaid_client_id: str = ""
    plaid_secret: str = ""
    plaid_env: str = "sandbox"

    frontend_url: str = "http://localhost:5173"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")


settings = Settings()
