"""SuperGrok OAuth Client - Simple interface for Grok API"""

import requests

from .auth import SuperGrokOAuth
from .config import DEFAULT_XAI_BASE_URL, DEFAULT_XAI_MODEL


class SuperGrokClient:
    def __init__(self, auth_path: str = None, model: str = DEFAULT_XAI_MODEL):
        self.auth = SuperGrokOAuth(auth_path)
        self.model = model
        self.base_url = DEFAULT_XAI_BASE_URL

    def login(self):
        """Perform OAuth login"""
        self.auth.login()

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
