"""Load and save plain JSON config (API key). Stored only on the user's machine."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


@dataclass
class AppConfig:
    api_key: str = ""
    appearance_mode: str = "light"
    guided_mode: bool = True

    def to_json_dict(self) -> dict[str, Any]:
        return {
            "api_key": self.api_key,
            "appearance_mode": self.appearance_mode,
            "guided_mode": self.guided_mode,
        }


def load_config(path: Path) -> AppConfig:
    if not path.is_file():
        return AppConfig()
    try:
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
        if not isinstance(data, dict):
            return AppConfig()
        key = data.get("api_key", "")
        mode = data.get("appearance_mode", "light")
        guided = data.get("guided_mode", True)
        if not isinstance(key, str):
            key = ""
        if not isinstance(mode, str):
            mode = "light"
        if not isinstance(guided, bool):
            guided = True
        mode_clean = mode.strip().lower()
        if mode_clean not in {"light", "dark", "system"}:
            mode_clean = "light"
        return AppConfig(
            api_key=key.strip(),
            appearance_mode=mode_clean,
            guided_mode=guided,
        )
    except (OSError, json.JSONDecodeError) as exc:
        logger.warning("Could not load config from %s: %s", path, exc)
        return AppConfig()


def save_config(path: Path, config: AppConfig) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(config.to_json_dict(), indent=2)
    path.write_text(text, encoding="utf-8")
