<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# SBOM — Intelliprompt

Software Bill of Materials (high level).

## Runtime (application)

| Component | Role |
|-----------|------|
| CPython ≥ 3.11 | Interpreter |
| `tkinter` (stdlib, Windows bundle) | Desktop UI |

## Application Python modules

| Dependency | Purpose |
|-------------|---------|
| *(none on PyPI)* | **`json`**, **`logging`**, **`urllib.request`**, **`threading`** only |

Third-party REST SDKs are intentionally **not** used to keep installs light.

## Tooling / development

| Tool | Purpose |
|------|---------|
| [uv](https://docs.astral.sh/uv/) | Virtual env + `uv run` launcher |
| setuptools | PEP 517 build backend for editable install |

[AMENDED 2026-05-08]: Initial SBOM entry for release **0.1.0**.

[AMENDED 2026-05-08]: Release **0.2.0** adds runtime dependency **customtkinter>=5** for
themed desktop UI components. Existing stdlib networking/logging approach remains unchanged.

[AMENDED 2026-05-08]: Runtime UI stack is now **customtkinter + tkinter base** with persisted
theme mode (`appearance_mode`) in local config.

[AMENDED 2026-05-08]: Release **0.3.0** adds internal module `prompt_interrogator.py` and
persists `guided_mode` in config. No new third-party dependency introduced.
