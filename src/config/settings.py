from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal

LLMProviderType = Literal["zenmux", "lmstudio", "puter", "gemini"]

class Settings(BaseSettings):
    """Application configuration settings."""
    # Provider selection
    llm_provider: LLMProviderType = "zenmux"
    
    # ZenMux API settings
    zenmux_api_key: str = ""
    zenmux_api_url: str = "https://zenmux.ai/api/v1"
    zenmux_model: str = "z-ai/glm-4.6v"
    
    # Puter API settings
    puter_api_key: str = ""
    puter_api_url: str = "https://api.puter.com/v1"
    puter_model: str = "z-ai/glm-4.7"

    # Gemini API settings
    gemini_api_key: str = ""
    gemini_model: str = "gemini-3-flash-preview" # Latest Gemini 3 Flash preview
    
    # LMStudio settings (local models)
    lmstudio_url: str = "http://localhost:1234/v1"
    lmstudio_model: str = "local-model"
    lmstudio_max_tokens: int = 500
    lmstudio_use_vision: bool = False

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

settings = Settings()
