<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# SUMMARY — Intelliprompt

**Intelliprompt** is a Windows-oriented **Python + tkinter** desktop app that **enhances prompts**
for clearer use with downstream AI assistants, using **Google Gemini** (`generateContent`).

## Quick links

- User-facing readme: [`README.md`](../README.md)
- Changelog: [`CHANGELOG.md`](CHANGELOG.md)
- SBOM / dependencies: [`SBOM.md`](SBOM.md)

## Run

From the repo root on Windows:

1. `build.bat`
2. `launch.bat`

## Code map

| Path | Role |
|------|------|
| `src/intelliprompt/ui.py` | Tk UI and worker thread orchestration |
| `src/intelliprompt/gemini_client.py` | Gemini REST caller |
| `src/intelliprompt/prompts.py` | System instruction + default model id |
| `src/intelliprompt/config_store.py` | Local JSON API key persistence |
| `src/intelliprompt/log_setup.py` | Rotating log files |

**Current version:** 0.1.0 (`pyproject.toml`, `CHANGELOG.md`).

[AMENDED 2026-05-08]: Default Gemini REST model is **`gemini-2.5-flash`** (see `src/intelliprompt/prompts.py`).

[AMENDED 2026-05-08]: Release **0.1.1** — default model **`gemini-3.1-flash-lite`**; UI shows **model in use**, **key file path**, and **Copy enhanced prompt**. Authoritative version: `pyproject.toml` + **`CHANGELOG.md`** (line “**Current version:** 0.1.0” is historical).

[AMENDED 2026-05-08]: Release **0.2.0** — UI migrated to **CustomTkinter** with themed cards,
improved visual hierarchy, and centralized theme tokens in `ui_constants.py`.

[AMENDED 2026-05-08]: Release **0.2.1** — theme engine upgraded with **light/dark/system**
mode switcher, live preview, and persisted theme preference in `config.json`.

[AMENDED 2026-05-08]: Release **0.3.0** — added rule-based **Guided mode** with follow-up
questions before enhancement plus explicit **apply answers** and **skip now** actions.
