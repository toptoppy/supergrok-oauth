from supergrok_oauth.client import SuperGrokClient


def test_generate_retries_once_after_refresh(monkeypatch, tmp_path):
    client = SuperGrokClient(auth_path=str(tmp_path / "auth.json"), model="grok-test")
    client.auth.access_token = "expired-token"

    def get_token():
        return "expired-token"

    def refresh():
        client.auth.access_token = "fresh-token"
        return True

    client.auth.get_token = get_token
    client.auth.refresh = refresh

    calls = []

    class Response:
        def __init__(self, status_code):
            self.status_code = status_code

        def raise_for_status(self):
            if self.status_code >= 400:
                raise AssertionError("final response should not raise")

        def json(self):
            return {"choices": [{"message": {"content": "hello"}}]}

    def post(url, json, headers, timeout):
        calls.append((url, json, headers.copy(), timeout))
        if len(calls) == 1:
            return Response(401)
        return Response(200)

    monkeypatch.setattr("supergrok_oauth.client.requests.post", post)

    assert client.generate("Say hello") == "hello"
    assert len(calls) == 2
    assert calls[0][2]["Authorization"] == "Bearer expired-token"
    assert calls[1][2]["Authorization"] == "Bearer fresh-token"
    assert calls[1][1]["model"] == "grok-test"
    assert calls[1][1]["messages"] == [{"role": "user", "content": "Say hello"}]
