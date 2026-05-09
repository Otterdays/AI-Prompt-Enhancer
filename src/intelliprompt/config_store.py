"""Load and save plain JSON config (API key). Stored only on the user's machine."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from intelliprompt.theme_engine import DEFAULT_ACCENT, DEFAULT_UI_PALETTE, normalize_accent, normalize_ui_palette

logger = logging.getLogger(__name__)


@dataclass
class AppConfig:
    api_key: str = ""
    appearance_mode: str = "light"
    guided_mode: bool = True
    enhance_mode: str = "Balanced"
    auto_copy: bool = False
    color_theme: str = DEFAULT_ACCENT
    ui_palette: str = DEFAULT_UI_PALETTE

    def to_json_dict(self) -> dict[str, Any]:
        return {
            "api_key": self.api_key,
            "appearance_mode": self.appearance_mode,
            "guided_mode": self.guided_mode,
            "enhance_mode": self.enhance_mode,
            "auto_copy": self.auto_copy,
            "color_theme": normalize_accent(self.color_theme),
            "ui_palette": normalize_ui_palette(self.ui_palette),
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
        enhance_mode = data.get("enhance_mode", "Balanced")
        auto_copy = data.get("auto_copy", False)
        accent = data.get("color_theme", DEFAULT_ACCENT)
        ui_palette = data.get("ui_palette", DEFAULT_UI_PALETTE)
        if not isinstance(key, str):
            key = ""
        if not isinstance(mode, str):
            mode = "light"
        if not isinstance(guided, bool):
            guided = True
        if not isinstance(enhance_mode, str) or enhance_mode not in {"Concise", "Balanced", "Detailed"}:
            enhance_mode = "Balanced"
        if not isinstance(auto_copy, bool):
            auto_copy = False
        if not isinstance(accent, str):
            accent = DEFAULT_ACCENT
        if not isinstance(ui_palette, str):
            ui_palette = DEFAULT_UI_PALETTE
        mode_clean = mode.strip().lower()
        if mode_clean not in {"light", "dark", "system"}:
            mode_clean = "light"
        return AppConfig(
            api_key=key.strip(),
            appearance_mode=mode_clean,
            guided_mode=guided,
            enhance_mode=enhance_mode,
            auto_copy=auto_copy,
            color_theme=normalize_accent(accent),
            ui_palette=normalize_ui_palette(ui_palette),
        )
    except (OSError, json.JSONDecodeError) as exc:
        logger.warning("Could not load config from %s: %s", path, exc)
        return AppConfig()


def save_config(path: Path, config: AppConfig) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(config.to_json_dict(), indent=2)
    path.write_text(text, encoding="utf-8")
