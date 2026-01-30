from browser_use.llm.openai.chat import ChatOpenAI
from src.core.interfaces import LLMProvider
from src.config.settings import settings

class PuterLLMProvider(LLMProvider):
    """
    Implementation of LLMProvider for Puter AI using browser-use's native ChatOpenAI.
    Puter AI provides an OpenAI-compatible endpoint that works with a Puter Auth Token.
    """
    def __init__(self):
        self._llm = ChatOpenAI(
            base_url=settings.puter_api_url,
            api_key=settings.puter_api_key,
            model=settings.puter_model,
            temperature=0.1,
            max_retries=10,
            timeout=120, # Increased for Vision processing
        )

    def get_llm_model(self):
        return self._llm
