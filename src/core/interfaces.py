from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

class LLMProvider(ABC):
    """Abstract base class for LLM providers."""
    
    @abstractmethod
    def get_llm_model(self) -> Any:
        """Returns the configured LLM model instance."""
        pass

class BrowserAgent(ABC):
    """Abstract base class for the browser agent."""
    
    @abstractmethod
    async def run_task(self, task: str) -> str:
        """Runs a given task and returns the result."""
        pass
