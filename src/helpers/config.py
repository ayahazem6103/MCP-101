from pydantic_settings import BaseSettings



class Settings(BaseSettings):
    GOOGLE_GEMINI_ACCESS_TOKEN: str = ""
    OLLAMA_CLOUD_ACCESS_TOKEN: str = ""
    OLLAMA_CLOUD_BASE_API: str = ""
    
    class Config:
        env_file = ".env"

    
def get_settings() -> Settings:
    return Settings()