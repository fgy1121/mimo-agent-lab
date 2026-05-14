from __future__ import annotations

import json
from typing import Any, Dict, List

import requests

from app.config import Settings


class MiMoClientError(RuntimeError):
    """Raised when MiMo API requests fail."""


class MiMoClient:
    """Small OpenAI-compatible client wrapper for MiMo-like chat APIs.

    The exact MiMo endpoint, model name, and request schema should be adjusted
    according to the official documentation you receive after applying.
    """

    def __init__(self, settings: Settings):
        self.settings = settings

    def chat(self, messages: List[Dict[str, str]]) -> str:
        if self.settings.mock or not self.settings.api_key:
            return self._mock_response(messages)

        url = f"{self.settings.api_base_url}/chat/completions"
        payload: Dict[str, Any] = {
            "model": self.settings.model,
            "messages": messages,
            "temperature": self.settings.temperature,
            "max_tokens": self.settings.max_tokens,
        }
        headers = {
            "Authorization": f"Bearer {self.settings.api_key}",
            "Content-Type": "application/json",
        }

        try:
            response = requests.post(url, headers=headers, data=json.dumps(payload), timeout=120)
            response.raise_for_status()
        except requests.RequestException as exc:
            raise MiMoClientError(f"MiMo API request failed: {exc}") from exc

        data = response.json()
        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise MiMoClientError(f"Unexpected MiMo API response: {data}") from exc

    def _mock_response(self, messages: List[Dict[str, str]]) -> str:
        user_message = next((m["content"] for m in reversed(messages) if m.get("role") == "user"), "")
        preview = user_message[:260].replace("\n", " ")
        return (
            "[Mock MiMo Response]\n"
            "当前处于 MIMO_MOCK=true，本次没有调用真实 API。\n\n"
            "已收到任务：\n"
            f"{preview}\n\n"
            "建议下一步：配置 MIMO_API_KEY、MIMO_API_BASE_URL、MIMO_MODEL 后再次运行。"
        )
