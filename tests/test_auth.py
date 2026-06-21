import json

from supergrok_oauth.auth import SuperGrokOAuth


def test_load_tokens_from_custom_path(tmp_path):
    auth_path = tmp_path / "auth.json"
    auth_path.write_text(
        json.dumps(
            {
                "access_token": "access-token",
                "refresh_token": "refresh-token",
                "token_endpoint": "https://example.test/token",
            }
        )
    )

    auth = SuperGrokOAuth(auth_path=str(auth_path))

    assert auth._load_tokens() is True
    assert auth.access_token == "access-token"
    assert auth.refresh_token == "refresh-token"
    assert auth.token_endpoint == "https://example.test/token"


def test_refresh_updates_saved_tokens(tmp_path, monkeypatch):
    auth_path = tmp_path / "auth.json"
    auth = SuperGrokOAuth(auth_path=str(auth_path))
    auth.refresh_token = "old-refresh-token"
    auth.token_endpoint = "https://example.test/token"

    class Response:
        status_code = 200

        def json(self):
            return {
                "access_token": "new-access-token",
                "refresh_token": "new-refresh-token",
            }

    def post(url, data, timeout):
        assert url == "https://example.test/token"
        assert data["grant_type"] == "refresh_token"
        assert data["refresh_token"] == "old-refresh-token"
        assert timeout == 20
        return Response()

    monkeypatch.setattr("supergrok_oauth.auth.requests.post", post)

    assert auth.refresh() is True
    assert auth.access_token == "new-access-token"
    assert auth.refresh_token == "new-refresh-token"

    saved = json.loads(auth_path.read_text())
    assert saved["access_token"] == "new-access-token"
    assert saved["refresh_token"] == "new-refresh-token"
