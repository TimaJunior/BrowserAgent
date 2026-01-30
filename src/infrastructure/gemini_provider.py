from browser_use import ChatGoogle
from src.core.interfaces import LLMProvider
from src.config.settings import settings
import os

class GeminiLLMProvider(LLMProvider):
    """
    Implementation of LLMProvider for Google Gemini API using browser-use's native wrapper.
    """
    def __init__(self):
        # ChatGoogle reads the API key from GOOGLE_API_KEY environment variable
        os.environ["GOOGLE_API_KEY"] = settings.gemini_api_key
        self._llm = ChatGoogle(model=settings.gemini_model)

    def get_llm_model(self):
        return self._llm
