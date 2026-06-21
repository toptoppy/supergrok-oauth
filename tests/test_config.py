import importlib

import supergrok_oauth.config as config


def test_xai_oauth_client_id_env_override(monkeypatch):
    monkeypatch.setenv("XAI_OAUTH_CLIENT_ID", "custom-client-id")

    reloaded = importlib.reload(config)

    assert reloaded.XAI_OAUTH_CLIENT_ID == "custom-client-id"

    monkeypatch.delenv("XAI_OAUTH_CLIENT_ID")
    importlib.reload(config)
