"""Command line interface for SuperGrok OAuth."""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Log in to SuperGrok OAuth or send a prompt.")
    parser.add_argument("prompt", nargs="?", help="Prompt to send after ensuring login")
    parser.add_argument("--auth-path", help="Custom token file path")
    from .config import DEFAULT_XAI_MODEL, KNOWN_XAI_CHAT_MODELS

    parser.add_argument(
        "--model",
        default=DEFAULT_XAI_MODEL,
        help=(
            f"Grok model name. Default: {DEFAULT_XAI_MODEL}. "
            f"Known examples: {', '.join(KNOWN_XAI_CHAT_MODELS)}"
        ),
    )
    args = parser.parse_args()

    from .client import SuperGrokClient

    client = SuperGrokClient(auth_path=args.auth_path, model=args.model)
    if args.prompt:
        print(client.generate(args.prompt))
    else:
        client.login()


if __name__ == "__main__":
    main()
