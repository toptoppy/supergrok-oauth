# SuperGrok OAuth

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-example_project-orange)

Standalone Python client for using the xAI Grok API with browser-based SuperGrok OAuth instead of an API key.

> **Disclaimer**: This is an unofficial project and is not affiliated with xAI. OAuth access depends on your account entitlement and the current behavior of xAI's platform.

## Why This Exists

Most Grok API integrations currently assume API-key authentication. This project explores an alternative path for eligible SuperGrok subscribers by using a browser-based OAuth PKCE flow to authenticate locally and call the Grok API without manually creating an API key.

The goal is to provide a working example and learning reference while waiting for a clearer official SDK-supported approach for using SuperGrok subscription access with Grok.

## Showcase Highlights

- Implements a browser-based OAuth PKCE flow without a backend service.
- Uses a temporary localhost callback server for secure local authorization.
- Stores tokens locally with restricted file permissions.
- Refreshes expired access tokens before retrying API requests.
- Includes mocked tests for authentication and API client behavior.
- Runs linting and tests through GitHub Actions CI.

## Features

- OAuth PKCE browser login
- Local token storage with restricted file permissions
- Automatic token refresh retry on expired API access tokens
- Simple Python API and `supergrok` command
- No third-party service between you and xAI

## Quick Start

```bash
git clone https://github.com/kananek-top/supergrok-oauth.git
cd supergrok-oauth
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/supergrok
.venv/bin/supergrok "Explain OAuth PKCE in one sentence."
```

The first `supergrok` command opens your browser for OAuth login. After login succeeds, tokens are stored locally at `./.grok-oauth/auth.json` relative to this project directory.

## How It Works

1. The client discovers xAI's OAuth endpoints.
2. It creates a PKCE verifier/challenge pair and opens the browser login flow.
3. A temporary local callback server receives the OAuth authorization code on `127.0.0.1:56121`.
4. The code is exchanged for OAuth tokens.
5. Tokens are stored locally with restricted file permissions and reused for API calls.

## Architecture Notes

The project is intentionally small so the OAuth flow is easy to inspect.

- `supergrok_oauth/auth.py` handles OAuth discovery, PKCE creation, browser login, token exchange, token storage, and refresh.
- `supergrok_oauth/client.py` provides a minimal Python client for calling the Grok chat completions endpoint.
- `supergrok_oauth/cli.py` exposes the same flow through the `supergrok` command.
- `supergrok_oauth/config.py` keeps OAuth endpoints, scopes, redirect settings, and API base URL in one place.

The client does not run a hosted backend, proxy requests, or send tokens to any third-party service. Authentication happens between the local machine, the browser, and xAI's OAuth/API endpoints.

`auth.x.ai` is used as the OpenID Connect issuer because it exposes the standard discovery document at `https://auth.x.ai/.well-known/openid-configuration`. Some tools and documentation may describe the user-facing login as happening through `accounts.x.ai`, but this client relies on the discoverable OAuth endpoints from `auth.x.ai`.

The default OAuth client ID is the same public client identifier used by existing xAI OAuth integrations such as Hermes Agent. It is not a secret, but it must be recognized by xAI's OAuth server. A randomly generated UUID will not work unless xAI has registered it as an OAuth client. If you have your own registered xAI OAuth client ID, override it with `XAI_OAUTH_CLIENT_ID`:

```bash
XAI_OAUTH_CLIENT_ID="your-registered-client-id" supergrok
```

## Install

```bash
pip install -e .
```

## Login

```bash
supergrok
```

The command opens your browser, completes OAuth locally on `127.0.0.1:56121`, and saves tokens to `./.grok-oauth/auth.json` relative to the directory where you run the command.

## Generate Text

```bash
supergrok "Write a short peaceful scene by the ocean."
```

Try a different model with `--model`:

```bash
supergrok --model grok-4.3 "Explain OAuth PKCE in one sentence."
```

## Known Model Examples

This project currently calls the chat completions endpoint. The model names below are documented as known examples from existing OAuth integrations and may depend on your account entitlement.

| Tool | Model | Notes |
|------|-------|-------|
| Chat | `grok-build-0.1` | Default; commonly auto-selected for OAuth flows |
| Chat | `grok-4.3` | Previous default |
| Chat | `grok-4.20-0309-reasoning` | Reasoning variant |
| Chat | `grok-4.20-0309-non-reasoning` | Non-reasoning variant |
| Chat | `grok-4.20-multi-agent-0309` | Multi-agent variant |
| Image | `grok-imagine-image` | Image generation model; not implemented in this client yet |
| Image | `grok-imagine-image-quality` | Higher-fidelity image generation model; not implemented in this client yet |
| Video | `grok-imagine-video` | Text-to-video model; not implemented in this client yet |
| Video | `grok-imagine-video-1.5-preview` | Image-to-video model; not implemented in this client yet |
| Video | `grok-imagine-video-1.5-2026-05-30` | Dated alias; not implemented in this client yet |

Or from Python:

```python
from supergrok_oauth import SuperGrokClient

client = SuperGrokClient()
print(client.generate("Write a short peaceful scene by the ocean."))
```

## Demo Flow

![SuperGrok OAuth CLI demo](Screenshot.png)

```bash
python -m pip install -e ".[dev]"
supergrok
supergrok "Summarize OAuth PKCE in one sentence."
pytest
ruff check .
```

## Custom Token Path

```python
from supergrok_oauth import SuperGrokClient

client = SuperGrokClient(auth_path="/path/to/auth.json")
```

## Requirements

- Python 3.11+
- `requests`
- A SuperGrok or eligible X plan with OAuth API access

## Configuration

| Variable | Default | Purpose |
|----------|---------|---------|
| `XAI_OAUTH_CLIENT_ID` | Public example client ID | Override the OAuth client ID if you have your own registered xAI OAuth app. |

## Notes

- This project is unofficial and not affiliated with xAI.
- OAuth access depends on your account entitlement.
- Tokens are stored locally; do not publish or commit token files.
- The default token path is `./.grok-oauth/auth.json` relative to the current working directory.
- This project does not proxy requests through any third-party service.
- See `SECURITY.md` for token handling and reporting guidance.

## Troubleshooting

### Browser Does Not Open

Copy the login URL printed in the terminal and open it manually in your browser.

### Port 56121 Is Already In Use

Close the process using that port, then run `supergrok` again. The redirect port is configured in `supergrok_oauth/config.py`.

### OAuth Entitlement Or Permission Error

Your account may not have OAuth API access through SuperGrok/X. This project only works for accounts with the required entitlement.

### Token Refresh Failed

Run `supergrok` again to complete a fresh browser login. If the issue persists, remove the local token file at `./.grok-oauth/auth.json` and retry.

## Planned Features

- Add a model listing command, such as `supergrok models`, using the xAI `/v1/models` endpoint when OAuth entitlement allows it.
- Explore image/video endpoints for known non-chat models while keeping the current client focused on chat completions.

## Next Technical Milestone

`v0.2.0` will focus on model discovery and token metadata:

- Add `supergrok models` for live model listing.
- Add a fallback display for known model examples.
- Store token expiry metadata when available.
- Refresh tokens before expiration.
- Improve remote/headless OAuth login support.

## Related References

- Hermes Agent xAI Grok OAuth guide: https://github.com/NousResearch/hermes-agent/blob/main/website/docs/guides/xai-grok-oauth.md

## More Guides

- English: `SUPERGROK_OAUTH_GUIDE.md`
