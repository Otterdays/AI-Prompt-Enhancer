<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# ARCHITECTURE — Intelliprompt

Overview of how the desktop app fits together.

```mermaid
flowchart TD
    Main["__main__.py"]
    UI["ui.py"]
    Gem["gemini_client.py"]
    Log["log_setup.py"]
    Cfg["config_store.py"]

    Main --> Log
    Main --> UI
    UI --> Gem
    UI --> Cfg
    Gem --> Rest["Gemini REST HTTPS"]
```

## Data flow

1. User edits prompt and invokes **Enhance** (button or Ctrl+Enter).
2. **`ui.py`** runs **`enhance_prompt`** in a **daemon thread**.
3. Results and errors marshal back via **`Tk.after`** onto the UI thread.

## Persistence

| Location | Contents |
|----------|----------|
| `%LOCALAPPDATA%/Intelliprompt/config.json` | Optional plain JSON API key |
| `%LOCALAPPDATA%/Intelliprompt/logs/` | Rotating `intelliprompt*.log` |

## Version **0.1.0**

- Default model **`gemini-2.5-flash`** declared in **`prompts.py`**.

[AMENDED 2026-05-08]: Model id updated to **`gemini-2.5-flash`** (2.0 Flash deprecated per Google docs).

[AMENDED 2026-05-08]: **0.1.1** — default **`gemini-3.1-flash-lite`**. **`ui.py`** labels show `DEFAULT_GEMINI_MODEL` and resolved `config.json` path for user clarity.

[AMENDED 2026-05-08]: **0.2.0** — presentation layer moved to **CustomTkinter** widgets and
theme tokens; data flow and Gemini client boundaries remain unchanged.

[AMENDED 2026-05-08]: **0.2.1** — UI layer now manages persisted `appearance_mode` setting and
applies theme changes live via CustomTkinter appearance engine.

[AMENDED 2026-05-08]: **0.3.0** — UI layer invokes `prompt_interrogator.py` to generate
rule-based follow-up questions, then either merges answers into the prompt or skips directly.
