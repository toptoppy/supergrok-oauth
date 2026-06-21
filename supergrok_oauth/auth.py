"""SuperGrok OAuth - PKCE Authentication Module"""

import base64
import hashlib
import json
import os
import secrets
import webbrowser
from datetime import datetime, timedelta, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

import requests

from .config import (
    XAI_OAUTH_CLIENT_ID,
    XAI_OAUTH_DISCOVERY_URL,
    XAI_OAUTH_REDIRECT_HOST,
    XAI_OAUTH_REDIRECT_PATH,
    XAI_OAUTH_REDIRECT_PORT,
    XAI_OAUTH_SCOPE,
)


class SuperGrokOAuth:
    def __init__(self, auth_path: str = None):
        self.auth_path = Path(auth_path) if auth_path else Path.cwd() / ".grok-oauth" / "auth.json"
        self.access_token = None
        self.refresh_token = None
        self.token_endpoint = None
        self.expires_at = None
        self.refresh_expires_at = None

    def _discover(self):
        resp = requests.get(XAI_OAUTH_DISCOVERY_URL, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        return {
            "authorization_endpoint": data["authorization_endpoint"],
            "token_endpoint": data["token_endpoint"],
        }

    def _pkce(self):
        verifier = base64.urlsafe_b64encode(os.urandom(64)).decode("ascii").rstrip("=")[:128]
        challenge = (
            base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest())
            .decode("ascii")
            .rstrip("=")
        )
        return verifier, challenge

    def _build_auth_url(self):
        """Return (auth_url, verifier, state) for manual or browser flow."""
        discovery = self._discover()
        verifier, challenge = self._pkce()
        state = secrets.token_urlsafe(16)

        params = {
            "client_id": XAI_OAUTH_CLIENT_ID,
            "redirect_uri": f"http://{XAI_OAUTH_REDIRECT_HOST}:{XAI_OAUTH_REDIRECT_PORT}{XAI_OAUTH_REDIRECT_PATH}",
            "response_type": "code",
            "scope": XAI_OAUTH_SCOPE,
            "state": state,
            "code_challenge": challenge,
            "code_challenge_method": "S256",
        }

        auth_url = f"{discovery['authorization_endpoint']}?{urlencode(params)}"
        return auth_url, verifier, state, discovery["token_endpoint"]

    def login(self, manual: bool = False):
        """Perform OAuth login.

        If manual=True, print the URL and wait for the user to paste the code.
        Useful for headless / SSH / container environments.
        """
        auth_url, verifier, state, token_endpoint = self._build_auth_url()

        print("Opening browser for login...")
        print(f"If it does not open automatically, visit:\n{auth_url}\n")

        if not manual:
            try:
                webbrowser.open(auth_url)
            except Exception:
                print("Could not open browser automatically.")

        code = None
        if manual:
            print("Paste the full callback URL or just the 'code' parameter after you authorize:")
            user_input = input("Code or callback URL: ").strip()
            # Try to extract code if full URL was pasted
            if "code=" in user_input:
                qs = parse_qs(urlparse(user_input).query)
                code = qs.get("code", [None])[0]
            else:
                code = user_input
        else:
            # Browser flow (existing)
            class Handler(BaseHTTPRequestHandler):
                def do_GET(s):
                    if s.path.startswith(XAI_OAUTH_REDIRECT_PATH):
                        query = parse_qs(urlparse(s.path).query)
                        self._auth_error = query.get("error", [None])[0]
                        self._auth_code = query.get("code", [None])[0]
                        self._auth_state = query.get("state", [None])[0]
                        s.send_response(200)
                        s.end_headers()
                        if self._auth_error:
                            s.wfile.write(b"Login failed. You can close this window.")
                        else:
                            s.wfile.write(b"Login successful. You can close this window.")
                    else:
                        s.send_response(404)
                        s.end_headers()

            server = HTTPServer((XAI_OAUTH_REDIRECT_HOST, XAI_OAUTH_REDIRECT_PORT), Handler)
            server.handle_request()
            server.server_close()

            if getattr(self, "_auth_error", None):
                raise RuntimeError(f"OAuth login failed: {self._auth_error}")
            if getattr(self, "_auth_state", None) != state:
                raise RuntimeError("OAuth login failed: state mismatch")
            code = getattr(self, "_auth_code", None)

        if not code:
            raise RuntimeError("Failed to get authorization code")

        # Exchange code
        token_resp = requests.post(
            token_endpoint,
            data={
                "grant_type": "authorization_code",
                "client_id": XAI_OAUTH_CLIENT_ID,
                "code": code,
                "redirect_uri": f"http://{XAI_OAUTH_REDIRECT_HOST}:{XAI_OAUTH_REDIRECT_PORT}{XAI_OAUTH_REDIRECT_PATH}",
                "code_verifier": verifier,
            },
            timeout=30,
        )
        token_resp.raise_for_status()
        tokens = token_resp.json()

        self.access_token = tokens["access_token"]
        self.refresh_token = tokens.get("refresh_token")
        self.token_endpoint = token_endpoint

        self._parse_and_store_expiry(tokens)
        self._save_tokens()
        print("Login successful! Tokens saved.")

    def login_manual(self):
        """Convenience method for headless environments."""
        return self.login(manual=True)

    def _parse_and_store_expiry(self, tokens: dict):
        now = datetime.now(timezone.utc)

        if "expires_in" in tokens:
            try:
                expires_in = int(tokens["expires_in"])
                self.expires_at = now + timedelta(seconds=expires_in)
            except (ValueError, TypeError):
                self.expires_at = None

        if "refresh_token_expires_in" in tokens:
            try:
                rti = int(tokens["refresh_token_expires_in"])
                self.refresh_expires_at = now + timedelta(seconds=rti)
            except (ValueError, TypeError):
                self.refresh_expires_at = None

    def _save_tokens(self):
        self.auth_path.parent.mkdir(parents=True, exist_ok=True)
        data = {
            "access_token": self.access_token,
            "refresh_token": self.refresh_token,
            "token_endpoint": self.token_endpoint,
        }
        if self.expires_at:
            data["expires_at"] = self.expires_at.isoformat()
        if self.refresh_expires_at:
            data["refresh_expires_at"] = self.refresh_expires_at.isoformat()

        self.auth_path.write_text(json.dumps(data, indent=2))
        os.chmod(self.auth_path, 0o600)

    def _load_tokens(self):
        if not self.auth_path.exists():
            return False
        data = json.loads(self.auth_path.read_text())
        self.access_token = data.get("access_token")
        self.refresh_token = data.get("refresh_token")
        self.token_endpoint = data.get("token_endpoint")

        if "expires_at" in data:
            try:
                self.expires_at = datetime.fromisoformat(data["expires_at"])
            except Exception:
                self.expires_at = None
        else:
            self.expires_at = None

        if "refresh_expires_at" in data:
            try:
                self.refresh_expires_at = datetime.fromisoformat(data["refresh_expires_at"])
            except Exception:
                self.refresh_expires_at = None
        else:
            self.refresh_expires_at = None

        return bool(self.access_token and self.refresh_token)

    def needs_refresh(self, buffer_seconds: int = 300) -> bool:
        if not self.access_token:
            return True
        if not self.expires_at:
            return False
        now = datetime.now(timezone.utc)
        return (self.expires_at - now).total_seconds() < buffer_seconds

    def refresh(self):
        if not self.refresh_token or not self.token_endpoint:
            return False

        resp = requests.post(
            self.token_endpoint,
            data={
                "grant_type": "refresh_token",
                "client_id": XAI_OAUTH_CLIENT_ID,
                "refresh_token": self.refresh_token,
            },
            timeout=20,
        )
        if resp.status_code != 200:
            return False

        tokens = resp.json()
        self.access_token = tokens["access_token"]
        self.refresh_token = tokens.get("refresh_token", self.refresh_token)
        self._parse_and_store_expiry(tokens)
        self._save_tokens()
        return True

    def get_token(self):
        if not self.access_token:
            if not self._load_tokens():
                self.login()

        if self.needs_refresh():
            if self.refresh():
                pass
            else:
                self.login()

        return self.access_token
