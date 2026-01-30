from browser_use import Agent as BrowserUseLibAgent, Browser

from src.core.interfaces import BrowserAgent, LLMProvider
from src.config.settings import settings
from src.infrastructure.lmstudio_provider import LMStudioLLMProvider
import asyncio

class BrowserUseAgent(BrowserAgent):
    """
    Adapter for the browser-use library's Agent.
    """
    def __init__(self, llm_provider: LLMProvider):
        self.llm = llm_provider.get_llm_model()
        self.llm_provider = llm_provider
        
        # Initialize browser with default settings
        self.browser = Browser(headless=False)


    async def run_task(self, task: str) -> str:
        """
        Runs the agent task using the browser-use library.
        """
        extend_message = (
            "CRITICAL: You MUST use ONLY the fields defined in the tool schema. "
            "For actions like 'click' or 'input', you MUST provide the numeric 'index' (e.g., {\"index\": 24}). "
            "NEVER include 'element_info', 'description', or any other extra fields in the tool call. "
            "Output MUST be RAW JSON without markdown blocks. "
            "Example of a correct input action: {\"input\": {\"index\": 1, \"text\": \"search query\"}} "
            "Example of an incorrect action (DO NOT DO THIS): {\"input\": {\"index\": 1, \"element_info\": \"...\", \"text\": \"...\"}} "
            "Use DOUBLE QUOTES (\") for all keys and strings. No single quotes (')."
        )

        # Determine if vision should be used based on the actual provider instance
        use_vision = True
        if isinstance(self.llm_provider, LMStudioLLMProvider):
             use_vision = settings.lmstudio_use_vision

        agent = BrowserUseLibAgent(
            task=task,
            llm=self.llm,
            use_vision=use_vision,
            browser=self.browser, # Inject custom browser
            extend_system_message=extend_message
        )
        result = await agent.run()
        # Clean up browser session manually or use context manager if architected differently
        # For this simple adapter, we rely on agent logic or persistent session
        
        return str(result)


