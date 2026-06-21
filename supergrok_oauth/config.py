import os

XAI_OAUTH_ISSUER = "https://auth.x.ai"
XAI_OAUTH_DISCOVERY_URL = f"{XAI_OAUTH_ISSUER}/.well-known/openid-configuration"
DEFAULT_XAI_OAUTH_CLIENT_ID = "b1a00492-073a-47ea-816f-4c329264a828"
XAI_OAUTH_CLIENT_ID = os.getenv("XAI_OAUTH_CLIENT_ID", DEFAULT_XAI_OAUTH_CLIENT_ID)
XAI_OAUTH_SCOPE = "openid profile email offline_access grok-cli:access api:access"
XAI_OAUTH_REDIRECT_HOST = "127.0.0.1"
XAI_OAUTH_REDIRECT_PORT = 56121
XAI_OAUTH_REDIRECT_PATH = "/callback"
DEFAULT_XAI_BASE_URL = "https://api.x.ai/v1"
DEFAULT_XAI_MODEL = "grok-build-0.1"
KNOWN_XAI_CHAT_MODELS = [
    "grok-build-0.1",
    "grok-4.3",
    "grok-4.20-0309-reasoning",
    "grok-4.20-0309-non-reasoning",
    "grok-4.20-multi-agent-0309",
]
KNOWN_XAI_IMAGE_MODELS = [
    "grok-imagine-image",
    "grok-imagine-image-quality",
]
KNOWN_XAI_VIDEO_MODELS = [
    "grok-imagine-video",
    "grok-imagine-video-1.5-preview",
    "grok-imagine-video-1.5-2026-05-30",
]
