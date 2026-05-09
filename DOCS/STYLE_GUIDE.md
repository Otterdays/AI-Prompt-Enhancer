<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# STYLE_GUIDE — Intelliprompt

Python **3.11+** • **≤100 chars/line**, **≤50 lines/function**, **≤400 lines/file** when practical.

## Versioning

- **Authoritative semver** lives in **`pyproject.toml`** and `intelliprompt.__version__`.
- Release notes: append-only sections in **`DOCS/CHANGELOG.md`** (Keep a Changelog).

## Layout / separation

- **UI (`ui.py`, `ui_constants.py`)**: no raw HTTP; state machine for guided mode, history nav, mode selection.
- **Theme (`theme_engine.py`)**: semantic color constants, accent palette definitions, normalization helpers.
- **API (`gemini_client.py`)**: network + parsing only; `enhance_prompt(key, text, mode)` merges mode suffix into system instruction.
- **`prompts.py`**: system instruction, **default model ID**, `ENHANCEMENT_MODES` dict (Concise/Balanced/Detailed style directives).
- **Config (`config_store.py`)**: `AppConfig` dataclass; persists api_key, appearance_mode, guided_mode, enhance_mode, auto_copy, color_theme.
- **Paths / logging**: `paths.py`, `log_setup.py`.

## Trace tags (optional)

Link non-obvious flow to docs with a short Python comment:

`# [TRACE: DOCS/ARCHITECTURE.md]`

Use sparingly — prefer clear names over comments.

## UI Features & Patterns

### Mode Selection (Concise / Balanced / Detailed)
- Segmented button in input card (row 3).
- `_on_mode_change(value)` saves to `AppConfig.enhance_mode`; persists immediately.
- Mode passed to `enhance_prompt(..., mode=selected)`.

### Session History
- `_history: list[tuple[str, str]]` stores `(input_text, output_text)` pairs.
- `_push_history(inp, out)` called after successful enhancement.
- Nav buttons (← →) call `_on_history_prev()` / `_on_history_next()` to restore both input + output.
- `_history_label_var` shows "N/total" or "No history"; updates in `_refresh_history_label()`.

### Auto-Copy
- Checkbox in input card (row 4, next to guided mode).
- `_on_toggle_auto_copy()` saves to `AppConfig.auto_copy`.
- `_finish_ok()` checks `_auto_copy_var.get()` and `clipboard_append()` if true.
- Status message overrides "Ready." to "Enhanced prompt copied to clipboard."

### Token Estimates
- Input stats: `_refresh_input_stats()` computes `chars // 4` as rough token count.
- Output stats: `_set_output()` does same calculation; shows "— " when empty.
- No API call; just visual feedback for context window planning.

## Error handling

- Use **typed / named** exceptions for API failures (`GeminiError`).
- **Log** failures at **`ERROR`** with stack traces; show **short** messages in the UI.
