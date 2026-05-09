"""Semantic UI palettes + CustomTkinter accent themes.

Palettes expose (light, dark) tuples for surfaces and text — CTk picks the correct side when
appearance is light/dark/system. Accent slugs load JSON packs shipped with CustomTkinter.

Seasonal/game-style presets are decorative color stories only — not endorsed by or affiliated with
any game or trademark holder (e.g. "Blocks (game vibe)" is a loose block-builder aesthetic).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final

# --- Status hues (consistent across palettes for predictable feedback) -------------
STATUS_ERROR: Final[tuple[str, str]] = ("#b42318", "#f87171")
STATUS_OK: Final[tuple[str, str]] = ("#117a43", "#4ade80")

# Built-in filenames under customtkinter/assets/themes/
ACCENT_THEMES: Final[tuple[str, ...]] = ("blue", "green", "dark-blue")

DEFAULT_APPEARANCE: Final[str] = "light"
DEFAULT_ACCENT: Final[str] = "blue"
DEFAULT_UI_PALETTE: Final[str] = "standard"


@dataclass(frozen=True)
class PaletteColors:
    window_bg: tuple[str, str]
    card_bg: tuple[str, str]
    card_border: tuple[str, str]
    text_main: tuple[str, str]
    text_muted: tuple[str, str]


_PALETTES: dict[str, PaletteColors] = {
    "standard": PaletteColors(
        window_bg=("#f5f7fb", "#16161d"),
        card_bg=("#ffffff", "#28282f"),
        card_border=("#d9e2f2", "#3f4553"),
        text_main=("#13151a", "#e8eaf0"),
        text_muted=("#505a6b", "#9aa3b2"),
    ),
    "midnight": PaletteColors(
        window_bg=("#e6e9f5", "#0a0c12"),
        card_bg=("#fdfdff", "#141722"),
        card_border=("#c7d4f0", "#2d3348"),
        text_main=("#0f1420", "#dde2f5"),
        text_muted=("#4f5b72", "#98a4c8"),
    ),
    "warm_paper": PaletteColors(
        window_bg=("#f7f3ec", "#14110e"),
        card_bg=("#fdfbf7", "#1f1b17"),
        card_border=("#e5ddd2", "#3d362f"),
        text_main=("#1c1712", "#f2eae2"),
        text_muted=("#5c534b", "#b9ada3"),
    ),
    "ocean": PaletteColors(
        window_bg=("#ecf5f9", "#0d1419"),
        card_bg=("#f7fbfd", "#18252d"),
        card_border=("#b9d9ea", "#2e4c5e"),
        text_main=("#0f171d", "#dceaf2"),
        text_muted=("#4f6675", "#93b1c5"),
    ),
    "forest": PaletteColors(
        window_bg=("#f0f8f3", "#0e1511"),
        card_bg=("#fafdf9", "#1a261f"),
        card_border=("#c5e3d4", "#365248"),
        text_main=("#0f1a13", "#e2eee6"),
        text_muted=("#4c6356", "#9bbdab"),
    ),
    "mono": PaletteColors(
        window_bg=("#f4f4f5", "#111113"),
        card_bg=("#ffffff", "#212124"),
        card_border=("#d4d4d8", "#52525e"),
        text_main=("#18181c", "#f4f4f5"),
        text_muted=("#525266", "#a1a1b3"),
    ),
    "rose": PaletteColors(
        window_bg=("#fcf5f9", "#120f13"),
        card_bg=("#fffafd", "#1f171d"),
        card_border=("#f0cce0", "#58364a"),
        text_main=("#1b1219", "#f5eaef"),
        text_muted=("#6b5663", "#c9aab9"),
    ),
    "violet": PaletteColors(
        window_bg=("#f4f2fc", "#100e18"),
        card_bg=("#faf8ff", "#1c1929"),
        card_border=("#d4cbf5", "#4b426d"),
        text_main=("#151225", "#ece9fb"),
        text_muted=("#57536f", "#b4acd6"),
    ),
    # --- Accessibility & low-stimulation ------------------------------------------------
    "high_contrast": PaletteColors(
        window_bg=("#ffffff", "#000000"),
        card_bg=("#fafafa", "#0a0a0a"),
        card_border=("#000000", "#ffffff"),
        text_main=("#000000", "#ffffff"),
        text_muted=("#1a1a1a", "#e8e8e8"),
    ),
    "reading_ease": PaletteColors(
        window_bg=("#f5f1e8", "#1e1c18"),
        card_bg=("#fdfcfa", "#2a2824"),
        card_border=("#c4baa8", "#6a6054"),
        text_main=("#2c2416", "#f2ebe0"),
        text_muted=("#5c5344", "#c9bdb0"),
    ),
    "focus_calm": PaletteColors(
        window_bg=("#eceff4", "#15171c"),
        card_bg=("#f7f9fc", "#1e2128"),
        card_border=("#c5cdd9", "#3d4654"),
        text_main=("#1a2230", "#dde4ef"),
        text_muted=("#4a5568", "#93a4b8"),
    ),
    # --- Playful / seasonal (inspired by games & holidays — not affiliated IP) ---------
    "minecraft_blocks": PaletteColors(
        window_bg=("#c8eaf6", "#1a251f"),
        card_bg=("#ede4cf", "#2a382f"),
        card_border=("#6b5344", "#c9a24d"),
        text_main=("#2d1f0f", "#d8f0c8"),
        text_muted=("#5c4330", "#9cb88c"),
    ),
    "holiday": PaletteColors(
        window_bg=("#ecf5f0", "#0c1a12"),
        card_bg=("#ffffff", "#16261c"),
        card_border=("#1e7a4d", "#c62828"),
        text_main=("#0d351f", "#e8fff0"),
        text_muted=("#2e6b4a", "#9fd4b2"),
    ),
    "halloween": PaletteColors(
        window_bg=("#fff3e8", "#16081c"),
        card_bg=("#fffaf6", "#2a1435"),
        card_border=("#7b1fa2", "#ef6c00"),
        text_main=("#261008", "#ffe0b8"),
        text_muted=("#bf360c", "#ce93d8"),
    ),
    "retro_terminal": PaletteColors(
        window_bg=("#e8efe8", "#070a07"),
        card_bg=("#f4faf4", "#0f160f"),
        card_border=("#2e7d32", "#33691e"),
        text_main=("#153018", "#b9ffb9"),
        text_muted=("#4a6b4a", "#69c069"),
    ),
}

PALETTE_MENU_ORDER: Final[tuple[str, ...]] = (
    "standard",
    "high_contrast",
    "reading_ease",
    "focus_calm",
    "midnight",
    "warm_paper",
    "ocean",
    "forest",
    "mono",
    "rose",
    "violet",
    "minecraft_blocks",
    "holiday",
    "halloween",
    "retro_terminal",
)

_PALETTE_DISPLAY: dict[str, str] = {
    "standard": "Standard",
    "high_contrast": "High contrast",
    "reading_ease": "Reading ease",
    "focus_calm": "Focus calm",
    "midnight": "Midnight",
    "warm_paper": "Warm paper",
    "ocean": "Ocean",
    "forest": "Forest",
    "mono": "Mono",
    "rose": "Rose",
    "violet": "Violet",
    "minecraft_blocks": "Blocks (game vibe)",
    "holiday": "Holiday",
    "halloween": "Halloween",
    "retro_terminal": "Retro terminal",
}

pairs: PaletteColors = _PALETTES[DEFAULT_UI_PALETTE]
_palette_slug: str = DEFAULT_UI_PALETTE

_SLUG_ALIASES: dict[str, str] = {
    "default": "standard",
    "warm": "warm_paper",
    "warmpaper": "warm_paper",
    "accessibility": "high_contrast",
    "accessible": "high_contrast",
    "a11y": "high_contrast",
    "hc": "high_contrast",
    "dyslexia": "reading_ease",
    "reading": "reading_ease",
    "calm": "focus_calm",
    "minecraft": "minecraft_blocks",
    "miner": "minecraft_blocks",
    "blocks": "minecraft_blocks",
    "christmas": "holiday",
    "xmas": "holiday",
    "retro": "retro_terminal",
    "terminal": "retro_terminal",
    "matrix": "retro_terminal",
}


def normalize_ui_palette(theme_id: object) -> str:
    raw = theme_id if isinstance(theme_id, str) else ""
    key = raw.strip().lower().replace("-", "_").replace(" ", "_")
    while "__" in key:
        key = key.replace("__", "_")
    compact = key.replace("_", "")

    if key in _PALETTES:
        return key

    redirected = _SLUG_ALIASES.get(key) or _SLUG_ALIASES.get(compact)
    if redirected is not None:
        key = redirected

    if compact in {"warm", "warmpaper"}:
        key = "warm_paper"

    if key not in _PALETTES:
        key = DEFAULT_UI_PALETTE
    return key


def ui_palette_slug() -> str:
    return _palette_slug


def ui_palette_display_name(slug: str) -> str:
    return _PALETTE_DISPLAY.get(slug, _PALETTE_DISPLAY[DEFAULT_UI_PALETTE])


def ui_palette_labels_for_menu() -> list[str]:
    return [_PALETTE_DISPLAY[s] for s in PALETTE_MENU_ORDER]


def slug_from_palette_label(display: str) -> str:
    inv = {_PALETTE_DISPLAY[k]: k for k in PALETTE_MENU_ORDER}
    return inv.get(display.strip(), DEFAULT_UI_PALETTE)


def set_ui_palette(slug: str) -> str:
    """Activate a semantic palette; returns normalized slug."""
    global pairs, _palette_slug
    slug = normalize_ui_palette(slug)
    pairs = _PALETTES[slug]
    _palette_slug = slug
    return slug


def normalize_accent(theme_id: object) -> str:
    raw = theme_id if isinstance(theme_id, str) else ""
    clean = raw.strip().lower().replace(" ", "-")
    return clean if clean in ACCENT_THEMES else DEFAULT_ACCENT


def describe_ui_resolution() -> str:
    try:
        import customtkinter as ctk

        return f"appearance_resolved={ctk.get_appearance_mode()}"
    except Exception as exc:
        return f"appearance_resolved=unknown ({type(exc).__name__})"


def describe_theme_context(accent_slug: str) -> str:
    return f"{describe_ui_resolution()} accent={accent_slug} palette={_palette_slug}"


def __getattr__(name: str) -> Any:
    """Map legacy uppercase names onto the active ``pairs`` (updates after palette change)."""
    _map = {
        "WINDOW_BG": "window_bg",
        "CARD_BG": "card_bg",
        "CARD_BORDER": "card_border",
        "TEXT_MAIN": "text_main",
        "TEXT_MUTED": "text_muted",
    }
    if name in _map:
        return getattr(pairs, _map[name])
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
