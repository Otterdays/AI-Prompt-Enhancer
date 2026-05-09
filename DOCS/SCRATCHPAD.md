<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# SCRATCHPAD — Intelliprompt

## Active tasks

- UI usability polish: add vertical scroll behavior for long card stacks.
  `[AMENDED 2026-05-08]` — Scrollable shell + pinned status landed (see CHANGELOG **[Unreleased]**); keep iterating on density/feature affordances here.
- Initial **0.1.0** implementation shipped from plan (desktop UI, Gemini REST, docs, batches).

## Blockers

- None known.

## Last actions (recent first)

1. 2026-05-08 — **0.4.4**: Denser chrome + richer quick actions — input/output toolbars (stats, clear/paste/copy, reuse output),
   **Show key** toggle, status shortcut hint; guided header bundles **Get AI suggestions** beside title.
2. 2026-05-08 — **0.4.3**: Fixed guided-panel grid overlap so suggestion rows no longer obscure Q2/Q3 labels (`row += 1` after assigning suggestion slot).
3. 2026-05-08 — Kept status strip fixed at bottom by placing it outside the scrollable content container.
4. 2026-05-08 — Added `CTkScrollableFrame` at app root so long UI content remains reachable without resizing.
5. 2026-05-08 — Bootstrapped `src/intelliprompt/` (tk UI, Gemini stdlib client, rotating logs).
6. 2026-05-08 — Added `DOCS/` (changelog, SBOM, summary, style) and Windows `*.bat`.
7. 2026-05-08 — `uv sync` verified; `compileall` on package OK.
8. 2026-05-08 — Appended `ARCHITECTURE.md` and `My_Thoughts.md` under `DOCS/` (preservation header).
9. 2026-05-08 — Reviewed `DOCS/gemini-3.1-flash-lite-page.md` vs provider docs; prepended preservation header + mirror notes appendix.
10. 2026-05-08 — **0.1.1**: switched default model to **`gemini-3.1-flash-lite`**; UI model + key path labels; copy-output button.
11. 2026-05-08 — **0.2.0**: migrated UI to **CustomTkinter** with themed card layout and centralized style tokens.
12. 2026-05-08 — **0.2.1**: enhanced theme engine with live mode switcher (light/dark/system) and persisted preference.
13. 2026-05-08 — **0.3.0**: added rule-based guided follow-up panel with apply/skip enhancement flow.

## Out-of-scope observations

- No PyInstaller bundle in **0.1.0** (keeps toolchain minimal; add later if needed).
