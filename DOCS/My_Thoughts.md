<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# My_Thoughts — Intelliprompt

## Decisions

- **Stdlib-only HTTP** avoids PyPI coupling and keeps SBOM trivial for a hobby utility.
- **Tkinter + uv** favors a predictable Windows path (`python.exe` bundles tk on official installers).
- **Plain JSON key storage** prioritizes simplicity; users who need stronger secrecy should use OS
  tooling or omit **Save key** and paste per session.

[AMENDED 2026-05-08]:
- Release **0.1.0** roadmap: UI polish (better prompt), feature pack (modes, history, auto-copy), dark theme support.

## Feature Design (2026-05-08)

### Enhancement Modes (Concise / Balanced / Detailed)
Segmented button selector in input card. Each mode appends a style directive to `SYSTEM_INSTRUCTION`:
- **Balanced** (default): no suffix — model chooses structure autonomously.
- **Concise**: directive tells model to collapse verbose instructions into short, dense bullets; prefer fragments over sentences.
- **Detailed**: directive tells model to expand implicit requirements; add clarifying sub-points where ambiguity exists.

Persisted to `AppConfig.enhance_mode`. Passed to `enhance_prompt(api_key, text, mode=...)`.

### Session History
In-memory list of `(input_text, output_text)` tuples, populated after each successful enhance. Navigation arrows (← →) on output card. Clicking:
- **← (prev)**: restores input + output from prior enhancement; shows "Viewing history 2/5."
- **→ (next)**: advances through history.
- **Boundary**: status "Already at start/end of history."

History is **not persisted** (session-only). Intended for rapid iteration within one session. No database overhead.

### Auto-Copy Toggle
Checkbox next to guided mode. When enabled, successful enhancement auto-copies output to clipboard; status shows "Enhanced prompt copied to clipboard." instead of "Ready." Persisted to `AppConfig.auto_copy`.

### Token Estimates
Both input and output stats now show token count: `words · chars · ≈tokens` (rough est. chars ÷ 4). Gives user sense of context window impact; no API call overhead.

## Architecture Notes

- **`theme_engine.py`** (user-added): centralized semantic colors + accent palette swapper. CustomTkinter color dict pairs.
- **`prompts.py`**: `ENHANCEMENT_MODES` dict maps mode names to style directive suffixes. `DEFAULT_ENHANCEMENT_MODE = "Balanced"`.
- **`gemini_client.py`**: `enhance_prompt(api_key, prompt, mode="Balanced")` merges mode suffix into system instruction before API call.
- **`config_store.py`**: `AppConfig` now tracks `enhance_mode`, `auto_copy`, `color_theme`. All three persisted to JSON config.
- **`ui.py`**: mode selector + history nav wired to handlers; `_push_history(inp, out)` on success. `_finish_ok()` handles auto-copy + history capture.
