<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# STYLE_GUIDE — Intelliprompt

Python **3.11+** • **≤100 chars/line**, **≤50 lines/function**, **≤400 lines/file** when practical.

## Versioning

- **Authoritative semver** lives in **`pyproject.toml`** and `intelliprompt.__version__`.
- Release notes: append-only sections in **`DOCS/CHANGELOG.md`** (Keep a Changelog).

## Layout / separation

- **UI (`ui.py`, `ui_constants.py`)**: no raw HTTP here.
- **API (`gemini_client.py`)**: network + parsing only.
- **`prompts.py`**: system instruction and **default model ID** constant.
- **Paths / config / logging**: `paths.py`, `config_store.py`, `log_setup.py`.

## Trace tags (optional)

Link non-obvious flow to docs with a short Python comment:

`# [TRACE: DOCS/ARCHITECTURE.md]`

Use sparingly — prefer clear names over comments.

## Error handling

- Use **typed / named** exceptions for API failures (`GeminiError`).
- **Log** failures at **`ERROR`** with stack traces; show **short** messages in the UI.
