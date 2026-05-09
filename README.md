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

Current release: **0.3.0** (see `DOCS/CHANGELOG.md`). Default model: **gemini-3.1-flash-lite** (shown in the app window).

## UI notes

- The app now uses a themed **CustomTkinter** card layout for better readability and focus.
- The header always shows the current model; credentials panel shows exact key file save path.
- Theme engine includes **light / dark / system** with live preview and persisted preference.
- Guided mode can ask follow-up questions before enhancement; you can apply answers or skip.
