"""User config loading."""

import os
from pathlib import Path

CONFIG_PATH = Path(
    os.environ.get("MDNORM_CONFIG", "~/.config/mdnorm/config.yml")
).expanduser()


def load_config(path: Path | None = None) -> dict:
    """Load the YAML config; returns {} when no config exists."""
    import yaml

    cfg_path = path or CONFIG_PATH
    if not cfg_path.exists():
        return {}
    with open(cfg_path) as fh:
        return yaml.safe_load(fh) or {}
