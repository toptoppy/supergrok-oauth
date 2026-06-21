# Contributing

Thanks for considering a contribution. This repository is an unofficial example project focused on demonstrating a local OAuth PKCE flow for eligible SuperGrok users.

## Development Setup

```bash
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e ".[dev]"
```

## Quality Checks

Run these before opening a pull request:

```bash
.venv/bin/python -m ruff check .
.venv/bin/python -m pytest
```

## Contribution Guidelines

- Keep changes small and focused.
- Add or update tests for behavior changes.
- Do not commit real OAuth tokens, authorization codes, or account-specific details.
- Avoid changing OAuth scopes, client IDs, or endpoints unless the behavior is verified and documented.
- Keep documentation clear that this project is unofficial and not affiliated with xAI.

## Reporting Bugs

When reporting a bug, include:

- Python version
- Operating system
- Command or code snippet used
- Full error message with private tokens removed
