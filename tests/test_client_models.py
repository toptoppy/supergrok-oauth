"""Tests for model listing (v0.2.0)."""
from supergrok_oauth.client import SuperGrokClient


def test_list_models_uses_known_when_no_token(monkeypatch, tmp_path):
    client = SuperGrokClient(auth_path=str(tmp_path / "auth.json"))

    models = client.list_models()
    assert isinstance(models, list)
    assert len(models) > 0
    assert any("grok" in m.lower() for m in models)


def test_list_models_calls_api(monkeypatch, tmp_path):
    auth_path = tmp_path / "auth.json"
    client = SuperGrokClient(auth_path=str(auth_path))
    client.auth.access_token = "fake-token"
    client.auth._load_tokens = lambda: True   # simulate loaded token file

    calls = []

    class Resp:
        status_code = 200
        def json(self):
            return {
                "data": [
                    {"id": "grok-build-0.1"},
                    {"id": "grok-4.3"},
                ]
            }
        def raise_for_status(self): pass

    def get(url, headers=None, timeout=None):
        calls.append(url)
        return Resp()

    monkeypatch.setattr("supergrok_oauth.client.requests.get", get)

    models = client.list_models()
    assert "grok-build-0.1" in models
    assert len(calls) == 1
