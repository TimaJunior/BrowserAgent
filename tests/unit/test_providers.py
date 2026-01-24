"""
Unit tests for LLM provider implementations and factory.
"""
import pytest
from unittest.mock import patch, MagicMock
from src.core.interfaces import LLMProvider
from src.infrastructure.provider_factory import create_llm_provider, _PROVIDER_REGISTRY


class TestProviderFactory:
    """Tests for provider_factory module."""
    
    def test_registry_contains_all_providers(self):
        """Verify all expected providers are in registry."""
        assert "zenmux" in _PROVIDER_REGISTRY
        assert "lmstudio" in _PROVIDER_REGISTRY
    
    def test_all_providers_implement_interface(self):
        """Verify all registered providers implement LLMProvider."""
        for provider_class in _PROVIDER_REGISTRY.values():
            assert issubclass(provider_class, LLMProvider)
    
    def test_create_unknown_provider_raises_error(self):
        """Factory should raise ValueError for unknown provider."""
        with pytest.raises(ValueError) as exc_info:
            create_llm_provider("unknown_provider")  # type: ignore
        assert "Unknown provider" in str(exc_info.value)
    
    @patch("src.infrastructure.provider_factory.ZenMuxLLMProvider")
    def test_create_zenmux_provider(self, mock_class):
        """Test factory creates ZenMux provider."""
        mock_instance = MagicMock(spec=LLMProvider)
        mock_class.return_value = mock_instance
        
        # Temporarily replace in registry
        original = _PROVIDER_REGISTRY["zenmux"]
        _PROVIDER_REGISTRY["zenmux"] = mock_class
        
        try:
            result = create_llm_provider("zenmux")
            mock_class.assert_called_once()
            assert result == mock_instance
        finally:
            _PROVIDER_REGISTRY["zenmux"] = original
    
    @patch("src.infrastructure.provider_factory.LMStudioLLMProvider")
    def test_create_lmstudio_provider(self, mock_class):
        """Test factory creates LMStudio provider."""
        mock_instance = MagicMock(spec=LLMProvider)
        mock_class.return_value = mock_instance
        
        # Temporarily replace in registry
        original = _PROVIDER_REGISTRY["lmstudio"]
        _PROVIDER_REGISTRY["lmstudio"] = mock_class
        
        try:
            result = create_llm_provider("lmstudio")
            mock_class.assert_called_once()
            assert result == mock_instance
        finally:
            _PROVIDER_REGISTRY["lmstudio"] = original


class TestLLMProviderInterface:
    """Tests verifying LSP compliance - all providers are substitutable."""
    
    def test_providers_are_substitutable(self):
        """All providers should be substitutable (LSP)."""
        for provider_name, provider_class in _PROVIDER_REGISTRY.items():
            # Check class has required method
            assert hasattr(provider_class, "get_llm_model"), \
                f"{provider_name} missing get_llm_model method"
