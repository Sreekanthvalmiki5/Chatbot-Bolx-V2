from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file=".env",extra="ignore",env_file_encoding="utf-8")
    OLLAMA_BASE_URL:str
    OLLAMA_MODEL:str
    BOLX_DB_URL:str
    CHATBOT_DB_URL:str
    LANGFUSE_PUBLIC_KEY: str
    LANGFUSE_SECRET_KEY: str
    LANGFUSE_HOST: str
    SQL_TIMEOUT_MS: int = 5000
    MAX_ROWS: int = 100
    LANGFUSE_BASE_URL:str
settings=Settings()