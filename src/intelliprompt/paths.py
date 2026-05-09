"""Application data directories under %LOCALAPPDATA%."""

from __future__ import annotations

import os
from pathlib import Path

APP_DIR_NAME = "Intelliprompt"


def app_data_root() -> Path:
    base = os.environ.get("LOCALAPPDATA") or ""
    if not base.strip():
        base = os.path.expanduser("~/.local/share")
    return Path(base) / APP_DIR_NAME


def config_dir() -> Path:
    return app_data_root()


def config_path() -> Path:
    return config_dir() / "config.json"


def logs_dir() -> Path:
    return app_data_root() / "logs"


def usage_stats_path() -> Path:
    return app_data_root() / "usage_stats.json"


def ensure_app_dirs() -> None:
    """Create config root and logs directory if missing."""
    config_dir().mkdir(parents=True, exist_ok=True)
    logs_dir().mkdir(parents=True, exist_ok=True)
