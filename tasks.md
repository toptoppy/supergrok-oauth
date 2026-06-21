# Showcase Readiness Tasks

> Updated 2026-06-21 after v0.1.0 release. See CHANGELOG.md for release notes.

## Must Do Before Publishing

- [x] Remove generated build artifacts from the repository:
  - `dist/`
  - `supergrok_oauth.egg-info/`
  - `__pycache__/`
- [x] Confirm no real OAuth token files are committed.
- [x] Confirm `./.grok-oauth/auth.json` is never included in the repository.
- [x] Add a clear disclaimer near the top of `README.md`:
  - This project is unofficial.
  - This project is not affiliated with xAI.
  - OAuth access depends on account entitlement and xAI platform behavior.
- [x] Update `pyproject.toml` author metadata with your name or GitHub handle.
- [x] Improve the README for portfolio visitors:
  - Problem this project solves
  - Key features
  - OAuth PKCE flow overview
  - CLI usage
  - Python API usage
  - Security notes

## Should Do

- [x] Add tests with mocked OAuth and API requests.
- [x] Add a `ruff` configuration for linting and formatting.
- [x] Add a simple CI workflow with GitHub Actions.
- [x] Add a demo section to the README.
- [x] Add a terminal screenshot or short GIF showing the CLI flow.
- [x] Rename the CLI command from `supergrok-login` to `supergrok` because prompt generation remains part of the command.

## Nice To Have

- [x] Add README badges for Python version, license, and project status.
- [x] Add `SECURITY.md` explaining local token storage and safe usage.
- [x] Add `CONTRIBUTING.md` if accepting outside contributions.
- [x] Add `CHANGELOG.md` for release history.
- [x] Add architecture notes describing the OAuth PKCE flow.
- [x] Add troubleshooting examples for common login and entitlement errors.

## Future Features / Follow-up Tasks (v0.2.0 Milestone)

- [ ] Add model listing support using the xAI `/v1/models` endpoint.
  - Implement `supergrok models` subcommand (or `--list-models`).
  - Fall back to `KNOWN_XAI_CHAT_MODELS` / image / video lists in config when the endpoint is unavailable or unauthorized.
- [ ] Compare available OAuth models with known model names from existing integrations such as Hermes Agent.
  - Document mapping between `grok-build-0.1`, `grok-4.x`, etc.
  - Note any differences in capabilities (reasoning, tools, vision) when using OAuth vs API-key path.
- [ ] Explore image and video endpoint support for known non-chat models.
  - Add basic support or examples for `grok-imagine-*` models if OAuth entitlement permits.
- [ ] Store token expiry metadata and refresh before expiration.
  - Parse `expires_in` (and `refresh_token` lifetime) from token response.
  - Proactively refresh access tokens before they expire instead of only on 401.
  - Persist `expires_at` / `refresh_expires_at` in the local `auth.json`.
- [ ] Improve remote/headless OAuth login support.
  - Add option for device-code flow or manual code entry (for SSH/containers without browser).
  - Support `XAI_OAUTH_HEADLESS=true` or similar for CI / server environments.
- [ ] (Hermes-related follow-up) Document and test compatibility with Hermes Agent `xai-oauth` provider.
  - Verify that tokens produced by this client can be used directly or adapted for Hermes `model.provider: xai-oauth`.
  - Add notes in SUPERGROK_OAUTH_GUIDE.md and Hermes integration examples.

## Final Pre-Publish Checklist

- [x] Run tests.
- [x] Run linting/formatting.
- [x] Verify install works from a clean virtual environment.
- [x] Verify CLI login command works.
- [x] Verify Python usage example works.
- [x] Review README from a first-time visitor perspective.
- [x] Check repository for secrets before publishing.

## Additional Follow-up Notes

- Current refresh logic (in `client.py`) is reactive (retry on 401). Move to proactive in v0.2.0.
- Config already defines `KNOWN_XAI_*_MODELS` lists — leverage these for graceful degradation until live discovery is added.
- Keep the project small and focused as a learning/reference implementation for the xAI OAuth PKCE flow used by tools like Hermes Agent.
