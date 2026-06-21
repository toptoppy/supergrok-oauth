"""SuperGrok OAuth Client - Simple interface for Grok API"""

import requests

from .auth import SuperGrokOAuth
from .config import (
    DEFAULT_XAI_BASE_URL,
    DEFAULT_XAI_MODEL,
    KNOWN_XAI_CHAT_MODELS,
    KNOWN_XAI_IMAGE_MODELS,
    KNOWN_XAI_VIDEO_MODELS,
)


class SuperGrokClient:
    def __init__(self, auth_path: str = None, model: str = DEFAULT_XAI_MODEL):
        self.auth = SuperGrokOAuth(auth_path)
        self.model = model
        self.base_url = DEFAULT_XAI_BASE_URL

    def login(self):
        """Perform OAuth login"""
        self.auth.login()

    def list_models(self):
        """List available models.

        Attempts live /v1/models only if a token is already present.
        Otherwise returns known model categories from config (no login prompt).
        """
        # Try to load existing token without triggering login
        has_token = self.auth._load_tokens() and self.auth.access_token

        if not has_token:
            # Non-interactive fallback
            return KNOWN_XAI_CHAT_MODELS + KNOWN_XAI_IMAGE_MODELS + KNOWN_XAI_VIDEO_MODELS

        token = self.auth.access_token
        url = f"{self.base_url}/models"
        headers = {"Authorization": f"Bearer {token}"}

        try:
            resp = requests.get(url, headers=headers, timeout=30)
            if resp.status_code == 401 and self.auth.refresh():
                headers["Authorization"] = f"Bearer {self.auth.access_token}"
                resp = requests.get(url, headers=headers, timeout=30)

            resp.raise_for_status()
            data = resp.json()
            live_models = [m["id"] for m in data.get("data", []) if "id" in m]
            if live_models:
                return live_models
        except Exception:
            pass

        return KNOWN_XAI_CHAT_MODELS + KNOWN_XAI_IMAGE_MODELS + KNOWN_XAI_VIDEO_MODELS

    def generate(self, prompt: str) -> str:
        """Generate text using Grok via OAuth"""
        token = self.auth.get_token()
        if not token:
            raise RuntimeError("No valid token. Please login first.")

        url = f"{self.base_url}/chat/completions"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }
        body = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
        }

        resp = requests.post(url, json=body, headers=headers, timeout=60)
        if resp.status_code == 401 and self.auth.refresh():
            headers["Authorization"] = f"Bearer {self.auth.access_token}"
            resp = requests.post(url, json=body, headers=headers, timeout=60)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]
