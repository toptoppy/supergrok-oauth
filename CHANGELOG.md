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
