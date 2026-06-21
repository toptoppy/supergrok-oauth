"""Command line interface for SuperGrok OAuth."""

import argparse
import sys

from .client import SuperGrokClient
from .config import DEFAULT_XAI_MODEL


def main() -> None:
    parser = argparse.ArgumentParser(description="Log in to SuperGrok OAuth or send a prompt.")
    parser.add_argument("command_or_prompt", nargs="?", help="models | prompt")
    parser.add_argument("--auth-path", help="Custom token file path")
    parser.add_argument(
        "--model",
        default=DEFAULT_XAI_MODEL,
        help="Grok model name for generation",
    )

    args = parser.parse_args()

    client = SuperGrokClient(auth_path=args.auth_path, model=args.model)

    if args.command_or_prompt == "models":
        models = client.list_models()
        for m in models:
            print(m)
        return

    if args.command_or_prompt:
        # Treat as prompt
        print(client.generate(args.command_or_prompt))
    else:
        client.login()


if __name__ == "__main__":
    main()
