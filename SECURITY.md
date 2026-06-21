# Security Policy

## Token Handling

This project stores OAuth tokens locally at `./.grok-oauth/auth.json` by default, relative to the directory where you run the command.

- Do not commit `auth.json` or any file containing OAuth tokens.
- Do not share terminal output that includes access tokens, refresh tokens, or authorization codes.
- Use `--auth-path` or `SuperGrokClient(auth_path=...)` if you need a custom token location.
- Token files are written with restricted file permissions (`0600`) on Unix-like systems.

## Local OAuth Callback

The OAuth login flow starts a temporary local HTTP server on `127.0.0.1:56121`.

- The callback server only listens on localhost.
- The server handles one OAuth callback request and then closes.
- The OAuth `state` value is validated before exchanging the authorization code.

## Secret Scanning Before Publishing

Before publishing or sharing this repository, check that no credentials are present:

```bash
rg "access_token|refresh_token|auth\.json" --glob '!/.venv/**' --glob '!**/.venv/**' .
```

Expected matches should only be documentation or source-code references, not real token values.

## Reporting Issues

If you find a security issue, avoid posting real tokens or private account details in a public issue. Open a private report if the hosting platform supports it, or contact the repository owner directly.
