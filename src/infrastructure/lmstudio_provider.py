from browser_use.llm.openai.chat import ChatOpenAI
from src.core.interfaces import LLMProvider
from src.config.settings import settings


class LMStudioLLMProvider(LLMProvider):
    """
    Implementation of LLMProvider for local models via LMStudio.
    
    LMStudio provides an OpenAI-compatible API endpoint.
    
    Configuration:
    - LMSTUDIO_URL: Base URL (e.g., http://localhost:1234/v1)
    - LMSTUDIO_MODEL: Model name as shown in LMStudio
    
    SOLID Compliance:
    - SRP: Only responsible for local LLM configuration
    - OCP: New local models can be added via settings without code changes
    - LSP: Substitutable with any LLMProvider implementation
    - ISP: Implements only get_llm_model() as required by interface
    - DIP: Depends on LLMProvider abstraction
    """
    
    def __init__(self):
        # Ensure URL ends with /v1 for OpenAI compatibility
        base_url = settings.lmstudio_url
        if not base_url.endswith("/v1"):
            base_url = base_url.rstrip("/") + "/v1"
        
        self._llm = ChatOpenAI(
            base_url=base_url,
            api_key="lm-studio",  # LMStudio ignores this but it's required
            model=settings.lmstudio_model,
            temperature=0,
            max_retries=3,
        )

    def get_llm_model(self):
        return self._llm
