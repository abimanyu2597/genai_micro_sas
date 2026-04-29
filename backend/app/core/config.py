from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    APP_NAME: str = "GenAI Agentic SaaS"
    LLM_PROVIDER: str = "demo"
    OPENAI_API_KEY: str = ""
    GROQ_API_KEY: str = ""
    CORS_ORIGINS: str = "http://localhost:3000"
    class Config:
        env_file = ".env"
settings = Settings()
