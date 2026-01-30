from browser_use.llm.openai.chat import ChatOpenAI
from src.core.interfaces import LLMProvider
from src.config.settings import settings

class ZenMuxLLMProvider(LLMProvider):
    """
    Implementation of LLMProvider for ZenMux API using browser-use's native ChatOpenAI.
    """
    def __init__(self):
        self._llm = ChatOpenAI(
            base_url=settings.zenmux_api_url,
            api_key=settings.zenmux_api_key,
            model=settings.zenmux_model,
            temperature=0.1, 
            max_retries=10,
            timeout=120, # Increased for Vision processing
        )

    def get_llm_model(self):
        return self._llm
