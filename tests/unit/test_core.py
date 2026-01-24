import pytest
from unittest.mock import MagicMock, AsyncMock
from src.core.interfaces import LLMProvider, BrowserAgent

# --- Mock Implementations for Testing ---
class MockLLMProvider(LLMProvider):
    def get_llm_model(self):
        return "mock_model"

class MockBrowserAgent(BrowserAgent):
    async def run_task(self, task: str) -> str:
        return f"Mock result for: {task}"

# --- Tests ---
def test_mock_llm_provider():
    provider = MockLLMProvider()
    assert provider.get_llm_model() == "mock_model"

@pytest.mark.asyncio
async def test_mock_browser_agent():
    agent = MockBrowserAgent()
    result = await agent.run_task("test task")
    assert result == "Mock result for: test task"
