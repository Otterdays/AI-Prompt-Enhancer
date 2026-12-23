<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# SCRATCHPAD — Intelliprompt

## Active tasks

- UI usability polish: add vertical scroll behavior for long card stacks.
  `[AMENDED 2026-05-08]` — Scrollable shell + pinned status landed (see CHANGELOG **[Unreleased]**); keep iterating on density/feature affordances here.
- Initial **0.1.0** implementation shipped from plan (desktop UI, Gemini REST, docs, batches).

## Blockers

- None known.

## Last actions (recent first)

0. 2026-12-23 — Audited repo for private/sensitive files (none found in tracked files); fixed main-thread safety for `_record_api_result` in `src/intelliprompt/ui.py`; updated `README.md` to v0.5.1; verified functional + UI smoke tests; updated GitHub visibility/description and pushed to `main`.
1. 2026-05-08 — **0.5.1**: Palette pack +7 — **High contrast**, **Reading ease**, **Focus calm**; playful **Holiday** /
   **Halloween** / **Blocks (game vibe)** / **Retro terminal**; slug aliases (`christmas`→Holiday, etc.); wider Palette menu.
2. 2026-05-08 — **0.5.0**: Expanded **Palettes** (8 presets) + persisted `ui_palette`, header **Palette** menu, registry-based
   live repaint across cards/labels/checkboxes alongside existing **Accent** CTk packs.
3. 2026-05-08 — **0.4.5**: Theme engine (`theme_engine.py`) — semantic **light/dark** CTk pairs, persisted **Accent** dropdown,
   safer loading-modal teardown + textbox reads during close; credentials **Copy config path**.
4. 2026-05-08 — **0.4.4**: Denser chrome + richer quick actions — input/output toolbars (stats, clear/paste/copy, reuse output),
   **Show key** toggle, status shortcut hint; guided header bundles **Get AI suggestions** beside title.
5. 2026-05-08 — **0.4.3**: Fixed guided-panel grid overlap so suggestion rows no longer obscure Q2/Q3 labels (`row += 1` after assigning suggestion slot).
6. 2026-05-08 — Kept status strip fixed at bottom by placing it outside the scrollable content container.
7. 2026-05-08 — Added `CTkScrollableFrame` at app root so long UI content remains reachable without resizing.
8. 2026-05-08 — Bootstrapped `src/intelliprompt/` (tk UI, Gemini stdlib client, rotating logs).
9. 2026-05-08 — Added `DOCS/` (changelog, SBOM, summary, style) and Windows `*.bat`.
10. 2026-05-08 — `uv sync` verified; `compileall` on package OK.
11. 2026-05-08 — Appended `ARCHITECTURE.md` and `My_Thoughts.md` under `DOCS/` (preservation header).
12. 2026-05-08 — Reviewed `DOCS/gemini-3.1-flash-lite-page.md` vs provider docs; prepended preservation header + mirror notes appendix.
13. 2026-05-08 — **0.1.1**: switched default model to **`gemini-3.1-flash-lite`**; UI model + key path labels; copy-output button.
14. 2026-05-08 — **0.2.0**: migrated UI to **CustomTkinter** with themed card layout and centralized style tokens.
15. 2026-05-08 — **0.2.1**: enhanced theme engine with live mode switcher (light/dark/system) and persisted preference.
16. 2026-05-08 — **0.3.0**: added rule-based guided follow-up panel with apply/skip enhancement flow.

## Out-of-scope observations

- No PyInstaller bundle in **0.1.0** (keeps toolchain minimal; add later if needed).
