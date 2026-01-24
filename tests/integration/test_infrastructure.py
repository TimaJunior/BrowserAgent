import pytest
from unittest.mock import patch, MagicMock, AsyncMock
from src.infrastructure.llm_provider import ZenMuxLLMProvider
from src.infrastructure.agent_adapter import BrowserUseAgent
from browser_use.llm.openai.chat import ChatOpenAI

def test_zenmux_llm_provider_initialization():
    """Test that ZenMuxLLMProvider initializes the ChatOpenAI model correctly."""
    # Mock ChatOpenAI to avoid actual network calls/API key validation during test
    with patch('src.infrastructure.llm_provider.ChatOpenAI') as MockChatOpenAI:
        mock_instance = MagicMock()
        MockChatOpenAI.return_value = mock_instance
        
        provider = ZenMuxLLMProvider()
        llm = provider.get_llm_model()
        
        # Verify ChatOpenAI was instantiated
        MockChatOpenAI.assert_called_once()
        assert llm == mock_instance

@pytest.mark.asyncio
async def test_agent_adapter_initialization():
    """Test that BrowserUseAgent initializes without errors."""
    with patch('src.infrastructure.llm_provider.ChatOpenAI') as MockChatOpenAI:
        provider = ZenMuxLLMProvider()
        agent = BrowserUseAgent(llm_provider=provider)
        assert agent.llm is not None
