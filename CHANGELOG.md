# Changelog

All notable changes to this project will be documented in this file.

## 0.2.0 - 2026-06-21

### Added
- Token expiry metadata (`expires_at`) stored in `auth.json`
- Proactive token refresh in `get_token()` (refreshes before expiry instead of only on 401)
- `supergrok models` command — lists available models
- Live `/v1/models` discovery with graceful fallback to known chat/image/video models
- Manual/headless login support: `supergrok login --manual`
- New `login(manual=True)` and `login_manual()` methods for SSH/containers/CI
- `list_models()` method on `SuperGrokClient`
- `needs_refresh()` helper on the auth class

### Changed
- CLI now uses proper subcommands (`login`, `models`) while preserving direct prompt usage
- Improved non-interactive behavior for model listing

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

### v0.3.0+
- Full device code flow support
- Better error messages for entitlement restrictions
- Image / video generation examples using known models
