"""User config loading and redaction."""

import os
from pathlib import Path

CONFIG_PATH = Path(
    os.environ.get("MDNORM_CONFIG", "~/.config/mdnorm/config.yml")
).expanduser()

SECRET_MARKERS = ("api_key", "secret", "token", "password")


def load_config(path: Path | None = None) -> dict:
    """Load the YAML config; returns {} when no config exists."""
    import yaml

    cfg_path = path or CONFIG_PATH
    if not cfg_path.exists():
        return {}
    with open(cfg_path) as fh:
        return yaml.safe_load(fh) or {}


def redact_secrets(cfg: dict) -> dict:
    """Return a copy of cfg with secret-looking values masked."""
    return {
        key: ("***" if any(m in key.lower() for m in SECRET_MARKERS) else value)
        for key, value in cfg.items()
    }
