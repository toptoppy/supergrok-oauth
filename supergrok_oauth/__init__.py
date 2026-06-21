"""SuperGrok OAuth client package."""

__all__ = ["SuperGrokClient", "SuperGrokOAuth"]


def __getattr__(name: str):
    if name == "SuperGrokClient":
        from .client import SuperGrokClient

        return SuperGrokClient
    if name == "SuperGrokOAuth":
        from .auth import SuperGrokOAuth

        return SuperGrokOAuth
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
