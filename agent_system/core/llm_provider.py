"""
LLM Provider Module - Supports multiple LLM providers including Xiaomi (Singapore).
Provides a unified interface for calling different LLM APIs.
"""

import os
import json
from abc import ABC, abstractmethod
from typing import Dict, Any, List, Optional
import requests


class LLMProvider(ABC):
    """Base class for LLM providers."""
    
    def __init__(self, api_key: str, base_url: str = None, model: str = None):
        self.api_key = api_key
        self.base_url = base_url
        self.model = model
        self.session = requests.Session()
        self.session.headers.update(self._get_headers())
    
    @abstractmethod
    def _get_headers(self) -> Dict[str, str]:
        """Get headers for API requests."""
        pass
    
    @abstractmethod
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Generate response from LLM."""
        pass
    
    @abstractmethod
    def get_model_name(self) -> str:
        """Get the model name."""
        pass


class XiaomiProvider(LLMProvider):
    """Xiaomi LLM Provider (Singapore region)."""
    
    def __init__(self, api_key: str, region: str = "singapore"):
        # Xiaomi API endpoints based on region
        endpoints = {
            "singapore": "https://api.xiaomi-ai.sg/v1",
            "china": "https://api.xiaomi-ai.cn/v1",
            "global": "https://api.xiaomi-ai.com/v1"
        }
        
        base_url = endpoints.get(region, endpoints["singapore"])
        model = os.getenv("XIAOMI_MODEL", "mi-llm-pro")
        
        super().__init__(api_key, base_url, model)
        self.region = region
    
    def _get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "X-Region": self.region
        }
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Generate response using Xiaomi API."""
        url = f"{self.base_url}/chat/completions"
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": kwargs.get("temperature", 0.7),
            "max_tokens": kwargs.get("max_tokens", 2048),
            "stream": False
        }
        
        try:
            response = self.session.post(url, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            
            if "choices" in data and len(data["choices"]) > 0:
                return data["choices"][0]["message"]["content"]
            else:
                raise ValueError("No response from Xiaomi API")
                
        except requests.exceptions.RequestException as e:
            raise Exception(f"Xiaomi API error: {str(e)}")
    
    def get_model_name(self) -> str:
        return f"Xiaomi ({self.region}) - {self.model}"


class OpenAIProvider(LLMProvider):
    """OpenAI Provider."""
    
    def __init__(self, api_key: str, model: str = None):
        model = model or os.getenv("OPENAI_MODEL", "gpt-4")
        super().__init__(api_key, "https://api.openai.com/v1", model)
    
    def _get_headers(self) -> Dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        url = f"{self.base_url}/chat/completions"
        
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": kwargs.get("temperature", 0.7),
            "max_tokens": kwargs.get("max_tokens", 2048),
        }
        
        response = self.session.post(url, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        
        return data["choices"][0]["message"]["content"]
    
    def get_model_name(self) -> str:
        return f"OpenAI - {self.model}"


class AnthropicProvider(LLMProvider):
    """Anthropic Provider."""
    
    def __init__(self, api_key: str, model: str = None):
        model = model or os.getenv("ANTHROPIC_MODEL", "claude-3-sonnet-20240229")
        super().__init__(api_key, "https://api.anthropic.com", model)
    
    def _get_headers(self) -> Dict[str, str]:
        return {
            "x-api-key": self.api_key,
            "Content-Type": "application/json",
            "anthropic-version": "2023-06-01"
        }
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        url = f"{self.base_url}/v1/messages"
        
        # Convert messages format for Anthropic
        system_message = ""
        chat_messages = []
        
        for msg in messages:
            if msg["role"] == "system":
                system_message = msg["content"]
            else:
                chat_messages.append(msg)
        
        payload = {
            "model": self.model,
            "max_tokens": kwargs.get("max_tokens", 2048),
            "messages": chat_messages
        }
        
        if system_message:
            payload["system"] = system_message
        
        response = self.session.post(url, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        
        return data["content"][0]["text"]
    
    def get_model_name(self) -> str:
        return f"Anthropic - {self.model}"


class MockProvider(LLMProvider):
    """Mock provider for testing without API calls."""
    
    def __init__(self):
        super().__init__("", "", "mock-model")
    
    def _get_headers(self) -> Dict[str, str]:
        return {}
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        last_message = messages[-1]["content"] if messages else ""
        return f"[Mock Response] I received your message: '{last_message[:50]}...'"
    
    def get_model_name(self) -> str:
        return "Mock Provider (No API)"


class ProviderFactory:
    """Factory for creating LLM providers."""
    
    PROVIDERS = {
        "xiaomi": XiaomiProvider,
        "xiaomi_singapore": XiaomiProvider,
        "openai": OpenAIProvider,
        "anthropic": AnthropicProvider,
        "mock": MockProvider
    }
    
    @classmethod
    def create_provider(cls, provider_name: str, api_key: str = None, **kwargs) -> LLMProvider:
        """Create a provider instance."""
        provider_class = cls.PROVIDERS.get(provider_name.lower())
        
        if not provider_class:
            available = ", ".join(cls.PROVIDERS.keys())
            raise ValueError(f"Unknown provider: {provider_name}. Available: {available}")
        
        if provider_name.lower() == "mock":
            return provider_class()
        
        if not api_key:
            raise ValueError(f"API key required for {provider_name}")
        
        return provider_class(api_key, **kwargs)
    
    @classmethod
    def list_providers(cls) -> List[str]:
        """List available providers."""
        return list(cls.PROVIDERS.keys())


class LLMManager:
    """Manages LLM provider selection and configuration."""
    
    def __init__(self, config_path: str = None):
        self.config_path = config_path or "llm_config.json"
        self.current_provider: Optional[LLMProvider] = None
        self.config = self._load_config()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from file."""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {
            "default_provider": "mock",
            "providers": {}
        }
    
    def _save_config(self):
        """Save configuration to file."""
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def configure_provider(self, provider_name: str, api_key: str, **kwargs):
        """Configure a provider."""
        if "providers" not in self.config:
            self.config["providers"] = {}
        
        self.config["providers"][provider_name] = {
            "api_key": api_key,
            **kwargs
        }
        self._save_config()
    
    def set_provider(self, provider_name: str):
        """Set the active provider."""
        provider_config = self.config["providers"].get(provider_name, {})
        api_key = provider_config.get("api_key")
        
        # Try environment variable if not in config
        if not api_key:
            env_var_map = {
                "xiaomi": "XIAOMI_API_KEY",
                "openai": "OPENAI_API_KEY",
                "anthropic": "ANTHROPIC_API_KEY"
            }
            api_key = os.getenv(env_var_map.get(provider_name, ""))
        
        self.current_provider = ProviderFactory.create_provider(
            provider_name,
            api_key,
            **{k: v for k, v in provider_config.items() if k != "api_key"}
        )
        
        self.config["default_provider"] = provider_name
        self._save_config()
    
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> str:
        """Generate response using current provider."""
        if not self.current_provider:
            # Default to mock if no provider set
            self.set_provider("mock")
        
        return self.current_provider.generate(messages, **kwargs)
    
    def get_current_model(self) -> str:
        """Get current model name."""
        if self.current_provider:
            return self.current_provider.get_model_name()
        return "No provider configured"
    
    def list_available_providers(self) -> List[str]:
        """List all available providers."""
        return ProviderFactory.list_providers()


# Global instance
llm_manager = LLMManager()
