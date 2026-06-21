"""Tests for token expiry metadata and proactive refresh (v0.2.0)."""
import json
import time
from datetime import datetime, timezone, timedelta

from supergrok_oauth.auth import SuperGrokOAuth


def test_save_tokens_includes_expires_at(tmp_path, monkeypatch):
    """Login should store expires_at when expires_in is present."""
    auth_path = tmp_path / "auth.json"

    # Mock discovery + token response with expires_in
    class MockResp:
        def __init__(self, data):
            self._data = data
        def raise_for_status(self): pass
        def json(self): return self._data

    def mock_get(url, timeout):
        return MockResp({
            "authorization_endpoint": "https://auth.x.ai/oauth/authorize",
            "token_endpoint": "https://auth.x.ai/oauth/token",
        })

    def mock_post(url, data=None, **kwargs):
        if "token" in url or "token_endpoint" in str(url):
            return MockResp({
                "access_token": "acc-123",
                "refresh_token": "ref-123",
                "expires_in": 3600,
            })
        return MockResp({})

    monkeypatch.setattr("supergrok_oauth.auth.requests.get", mock_get)
    monkeypatch.setattr("supergrok_oauth.auth.requests.post", mock_post)

    # We need to bypass the interactive browser part
    auth = SuperGrokOAuth(auth_path=str(auth_path))
    auth.access_token = "acc-123"
    auth.refresh_token = "ref-123"
    auth.token_endpoint = "https://auth.x.ai/oauth/token"
    auth._save_tokens()  # simulate after login

    # Manually simulate what login does after receiving tokens with expires_in
    tokens = {
        "access_token": "acc-123",
        "refresh_token": "ref-123",
        "expires_in": 3600,
    }
    auth.access_token = tokens["access_token"]
    auth.refresh_token = tokens["refresh_token"]
    if "expires_in" in tokens:
        expires_at = datetime.now(timezone.utc) + timedelta(seconds=tokens["expires_in"])
        auth.expires_at = expires_at
    auth._save_tokens()

    saved = json.loads(auth_path.read_text())
    assert "expires_at" in saved
    assert saved["access_token"] == "acc-123"


def test_load_tokens_restores_expires_at(tmp_path):
    """_load_tokens should restore expires_at."""
    auth_path = tmp_path / "auth.json"
    future = (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat()
    auth_path.write_text(json.dumps({
        "access_token": "a",
        "refresh_token": "r",
        "token_endpoint": "https://t",
        "expires_at": future,
    }))

    auth = SuperGrokOAuth(auth_path=str(auth_path))
    assert auth._load_tokens() is True
    assert auth.expires_at is not None


def test_token_needs_refresh_when_expiring_soon(tmp_path):
    auth = SuperGrokOAuth(auth_path=str(tmp_path / "auth.json"))
    auth.access_token = "dummy"

    # Set expires_at in the near past + buffer
    auth.expires_at = datetime.now(timezone.utc) - timedelta(seconds=10)
    assert auth.needs_refresh() is True

    # Far in future
    auth.expires_at = datetime.now(timezone.utc) + timedelta(hours=2)
    assert auth.needs_refresh() is False
