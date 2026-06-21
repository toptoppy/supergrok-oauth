# Showcase Readiness Tasks

> Updated 2026-06-21 — v0.2.0 implemented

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

- [x] Add model listing support using the xAI `/v1/models` endpoint.
  - Implement `supergrok models` subcommand.
  - Fall back to `KNOWN_XAI_CHAT_MODELS` / image / video lists in config when the endpoint is unavailable.
- [ ] Compare available OAuth models with known model names from existing integrations such as Hermes Agent.
  - Document mapping between `grok-build-0.1`, `grok-4.x`, etc.
- [ ] Explore image and video endpoint support for known non-chat models.
- [x] Store token expiry metadata and refresh before expiration.
  - Parse `expires_in` from token response.
  - Proactively refresh access tokens before they expire (instead of only on 401).
  - Persist `expires_at` in the local `auth.json`.
- [x] Improve remote/headless OAuth login support.
  - Add manual code entry via `supergrok login --manual`.
- [ ] (Hermes-related follow-up) Document and test compatibility with Hermes Agent `xai-oauth` provider.

## Final Pre-Publish Checklist

- [x] Run tests.
- [x] Run linting/formatting.
- [x] Verify install works from a clean virtual environment.
- [x] Verify CLI login command works.
- [x] Verify Python usage example works.
- [x] Review README from a first-time visitor perspective.
- [x] Check repository for secrets before publishing.
