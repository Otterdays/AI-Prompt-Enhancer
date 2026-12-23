# Intelliprompt

Intelliprompt is a small Windows-friendly desktop app that **improves your prompts** for clearer use with AI assistants. It uses **Google Gemini** over HTTPS. Your text is sent to Google when you click **Enhance**; review [Google AI / Gemini terms](https://ai.google.dev/terms) and your account policies.

## Prerequisites

- **Windows 10+**
- **Python 3.11+** (the repo pins 3.12 via `.python-version`; `uv` can install it)
- **[uv](https://docs.astral.sh/uv/)** on your `PATH`
- `customtkinter` (installed automatically by `uv sync`)

## Quick start

1. Run **`build.bat`** once (creates `.venv` and installs the project).
2. Run **`launch.bat`** to open the app.

Or from a terminal in this folder:

```bat
uv sync
uv run python -m intelliprompt
```

## Privacy and local files

- **API key:** Optional **Save key** writes `config.json` under `%LOCALAPPDATA%\Intelliprompt\` as **plain JSON** (not encrypted). Anyone with access to your user profile could read it.
- **Logs:** Rotating logs live in `%LOCALAPPDATA%\Intelliprompt\logs\`.

## Project layout

- Application code: `src/intelliprompt/`
- Status and changelog: `DOCS/`

## Version

Current release: **0.5.1** (see `DOCS/CHANGELOG.md`). Default model: **gemini-3.1-flash-lite** (shown in the app window).

## UI notes

- The app uses a themed **CustomTkinter** card layout with a scrollable container and pinned status bar.
- The header shows the active model, API usage counters, **light / dark / system** mode, **15 color palettes** (including High contrast, Reading ease, Focus calm, and seasonal themes), and **accent** selector.
- Credentials panel supports **Show key**, optional plain-JSON local save, and **Copy config path**.
- Input/output toolbars include live word/char/≈token estimates, Clear/Paste/Copy, **Re-enhance →**, **Ctrl+Enter** shortcut, **Enhancement style** (Concise / Balanced / Detailed), **Auto-copy**, and session **history navigation (← →)**.
- **Guided mode** can ask follow-up questions before enhancement with optional AI-generated suggestion chips, apply answers, or skip.
