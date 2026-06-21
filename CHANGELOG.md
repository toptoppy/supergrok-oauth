# Changelog

All notable changes to this project will be documented in this file.

## 0.1.0 - 2026-06-21

### Added

- Browser-based OAuth PKCE login flow for eligible SuperGrok/X accounts.
- Localhost OAuth callback handling on `127.0.0.1:56121`.
- Local token storage at `./.grok-oauth/auth.json` with restricted file permissions.
- Access-token refresh retry for expired API requests.
- `supergrok` CLI command for login and prompt generation.
- `SuperGrokClient` Python API.
- Mocked unit tests for token loading, token refresh, and client retry behavior.
- Ruff linting configuration.
- GitHub Actions CI workflow.
- Security and contribution documentation.
- README showcase sections, architecture notes, troubleshooting, and CLI screenshot.
- `XAI_OAUTH_CLIENT_ID` environment variable override for users with their own registered OAuth client ID.

### Planned

- Add model listing support using the xAI `/v1/models` endpoint when OAuth entitlement allows it.

## Next Technical Milestone

### v0.2.0 - Model Discovery And Token Metadata

- Add `supergrok models` to list available models from the xAI `/v1/models` endpoint.
- Display known chat/image/video model categories when live model discovery is unavailable.
- Store token expiry metadata when xAI returns `expires_in`.
- Refresh tokens before expiration instead of only retrying after a `401` response.
- Improve remote/headless login support for SSH, containers, and browser-only environments.
