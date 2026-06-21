# Connecting to Grok with SuperGrok OAuth (No API Key Needed)

**A gentle guide for SuperGrok users who want to use browser login instead of API keys.**

---

## Who Is This Guide For?

This guide is for people who:

- Have a **SuperGrok** subscription (or eligible X Premium+ plan)
- Want to connect to Grok using **OAuth** (browser login) instead of managing an API key
- Prefer not to use API keys

> **Note**: This OAuth method is **not enabled by default** in most tools. You will need to use a dedicated client or integrate it yourself.

---

## What You Need

Before starting, make sure you have:

1. An active **SuperGrok** subscription that includes API access
2. Python 3.11 or newer installed
3. A web browser (Chrome, Firefox, Safari, etc.)
4. Internet connection

---

## How SuperGrok OAuth Works (Simple Explanation)

When you use this method:

1. The program opens your browser and takes you to the xAI login page
2. You log in with your SuperGrok account
3. After successful login, a secure token is saved on your computer
4. This token is used to talk to Grok on your behalf
5. The token is automatically refreshed when needed

All of this happens locally on your machine. No data is sent to third parties.

---

## Step-by-Step Setup

### 1. Install the Package

Download or clone the `supergrok-oauth` package, then install it:

```bash
cd supergrok-oauth
pip install -e .
```

### 2. Run the Login Process

Use the CLI to start the login:

```bash
supergrok
```

Your browser will automatically open and ask you to log in to your SuperGrok account.

### 3. Complete the Login

- Log in with your SuperGrok credentials in the browser
- After login succeeds, you will see a message: **"Login successful!"**
- A token file will be saved at:

  ```
  ./.grok-oauth/auth.json
  ```

  This path is relative to the directory where you run the command.

You only need to do this once (or when the token expires).

---

## Making Your First Request

After logging in, you can generate text with just a few lines of code:

```python
from supergrok_oauth import SuperGrokClient

client = SuperGrokClient()
result = client.generate("Write a short peaceful scene by the ocean.")
print(result)
```

You can try another model from the CLI:

```bash
supergrok --model grok-4.3 "Explain OAuth PKCE in one sentence."
```

That’s it! The client will automatically use your saved token.

---

## Using a Custom Token Location

By default, tokens are saved at `./.grok-oauth/auth.json` relative to the current working directory.

If you want to use a different location, you can specify it when creating the client:

```python
client = SuperGrokClient(auth_path="/path/to/my/custom/auth.json")
```

---

## Important Things to Know

- This method **only works** if your SuperGrok subscription includes API access via OAuth.
- If your subscription does not support it, you may see an error and will need to use an API key instead.
- Tokens are stored locally with restricted file permissions.
- This OAuth method is **not automatically used** by most applications. You must explicitly use this client.
- This client discovers OAuth endpoints from `https://auth.x.ai/.well-known/openid-configuration`. The browser login page may still involve xAI's account/login surfaces.
- The OAuth client ID is a public identifier, not a secret. It must be registered by xAI. You can override it with `XAI_OAUTH_CLIENT_ID` if you have your own registered client ID.

---

## Troubleshooting

### Browser does not open automatically
→ Manually open the login URL shown in the terminal.

### "Tier denied" or permission error
→ Your subscription may not include API OAuth access. Consider using an API key instead.

### Token expired
→ The client will try to refresh automatically. If it fails, run the login again.

### Port 56121 is busy
→ Close any other program using that port, or modify the redirect port in the code.

---

## Summary

With SuperGrok OAuth, you can:

- Log in once using your browser
- Use Grok without managing API keys
- Store tokens securely on your computer
- Automatically refresh access when needed

This provides a convenient and private way to connect to Grok for users with a qualifying subscription.

---

**Last updated**: June 2026
