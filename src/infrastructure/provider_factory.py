"""
Factory module for creating LLM providers.

This module implements the Factory pattern to create the appropriate LLMProvider
based on configuration. This follows SOLID principles:

- SRP: Factory is solely responsible for provider instantiation
- OCP: New providers can be added by extending the mapping without modifying existing code
- DIP: Returns LLMProvider abstraction, not concrete implementations
"""
from typing import Dict, Type
from src.core.interfaces import LLMProvider
from src.config.settings import settings, LLMProviderType
from src.infrastructure.llm_provider import ZenMuxLLMProvider
from src.infrastructure.lmstudio_provider import LMStudioLLMProvider
from src.infrastructure.puter_provider import PuterLLMProvider
from src.infrastructure.gemini_provider import GeminiLLMProvider


# Provider registry - maps provider type to implementation class
# OCP: Add new providers here without modifying factory logic
_PROVIDER_REGISTRY: Dict[LLMProviderType, Type[LLMProvider]] = {
    "zenmux": ZenMuxLLMProvider,
    "lmstudio": LMStudioLLMProvider,
    "puter": PuterLLMProvider,
    "gemini": GeminiLLMProvider,
}


def create_llm_provider(provider_type: LLMProviderType | None = None) -> LLMProvider:
    """
    Factory function to create the configured LLM provider.
    
    Args:
        provider_type: Optional override for the provider type.
                      If None, uses the value from settings.
    
    Returns:
        LLMProvider: The configured LLM provider instance.
    
    Raises:
        ValueError: If the provider type is not supported.
    """
    provider = provider_type or settings.llm_provider
    
    if provider not in _PROVIDER_REGISTRY:
        available = ", ".join(_PROVIDER_REGISTRY.keys())
        raise ValueError(f"Unknown provider '{provider}'. Available: {available}")
    
    provider_class = _PROVIDER_REGISTRY[provider]
    return provider_class()
