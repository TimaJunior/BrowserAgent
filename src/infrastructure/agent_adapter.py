from browser_use import Agent as BrowserUseLibAgent
from src.core.interfaces import BrowserAgent, LLMProvider
from src.config.settings import settings
from src.infrastructure.lmstudio_provider import LMStudioLLMProvider # Import to check instance type
import asyncio

class BrowserUseAgent(BrowserAgent):
    """
    Adapter for the browser-use library's Agent.
    """
    def __init__(self, llm_provider: LLMProvider):
        self.llm = llm_provider.get_llm_model()
        self.llm_provider = llm_provider # Store provider for metadata check

    async def run_task(self, task: str) -> str:
        """
        Runs the agent task using the browser-use library.
        """
        # Additional instructions to extend (not override) the default system prompt
        extend_message = (
            "CRITICAL: You MUST use DOUBLE QUOTES (\") for ALL JSON keys and string values. "
            "NEVER use single quotes ('). "
            "If the information is visible on the page, extract it and finish the task immediately."
        )

        # Determine if vision should be used based on the actual provider instance
        # SOLID: Correctly identifying capabilities of the injected dependency
        use_vision = True
        if isinstance(self.llm_provider, LMStudioLLMProvider):
             use_vision = settings.lmstudio_use_vision

        agent = BrowserUseLibAgent(
            task=task,
            llm=self.llm,
            use_vision=use_vision,
            extend_system_message=extend_message
        )
        result = await agent.run()
        return str(result)


