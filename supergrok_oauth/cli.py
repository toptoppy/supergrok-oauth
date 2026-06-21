"""Command line interface for SuperGrok OAuth."""

import argparse

from .client import SuperGrokClient
from .config import DEFAULT_XAI_MODEL


def main() -> None:
    parser = argparse.ArgumentParser(description="SuperGrok OAuth client")
    subparsers = parser.add_subparsers(dest="command")

    # login
    login_p = subparsers.add_parser("login", help="Perform OAuth login")
    login_p.add_argument("--manual", action="store_true",
                         help="Manual/headless login (no browser auto-open)")
    login_p.add_argument("--auth-path", help="Custom token storage path")

    # models
    models_p = subparsers.add_parser("models", help="List available models")
    models_p.add_argument("--auth-path", help="Custom token storage path")

    # default generation
    parser.add_argument("prompt", nargs="?", help="Prompt to send (if no subcommand)")
    parser.add_argument("--model", default=DEFAULT_XAI_MODEL,
                        help="Model to use for generation")
    parser.add_argument("--auth-path", help="Custom token storage path")

    args = parser.parse_args()

    client = SuperGrokClient(auth_path=getattr(args, "auth_path", None),
                             model=getattr(args, "model", DEFAULT_XAI_MODEL))

    if args.command == "login":
        client.auth.login(manual=getattr(args, "manual", False))
        return

    if args.command == "models":
        for m in client.list_models():
            print(m)
        return

    if args.prompt:
        print(client.generate(args.prompt))
    else:
        # Default to login if nothing provided
        client.auth.login()


if __name__ == "__main__":
    main()
