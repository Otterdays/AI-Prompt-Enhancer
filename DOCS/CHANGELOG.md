<!-- PRESERVATION RULE: Never delete or replace content. Append or annotate only. -->

# Changelog

All notable changes to **Intelliprompt** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Main UI content is now wrapped in a vertical **scrollable container** to keep all controls
  reachable when guided follow-up sections make the window taller.
- Status strip is now pinned below the scroll container so status feedback remains visible while
  scrolling through long content.

## [0.4.4] — 2026-05-08

### Changed

- Denser default layout (tighter paddings, slightly shorter primary buttons, lowered minimum window height)
  plus more information on one screen.

### Added

- Input footer: word/character stats and compact **Clear / Paste / Copy input**.
- Output footer: **Copy output**, **Use output → input** (iteration loop), **Clear output**.
- API key row: **Show key** checkbox to toggle masking without leaving the credentials card.
- Status bar shortcut hint (**Ctrl+Enter → Enhance**) and usage line prefixed with active model id.
- Guided panel: suggestion refresh button beside the section title.

## [0.4.3] — 2026-05-08

### Fixed

- Guided follow-up: reserved a dedicated grid row for each question’s suggestion chips so the chips
  no longer occupy the row used for the next question label (all numbered prompts stay readable).

## [0.4.2] — 2026-05-08

### Fixed

- Resolved API usage counter lock edge case during call recording (deadlock prevention).
- Prevented stale async suggestion updates from applying after guided panel resets.
- Added suggestion-request in-flight guard to avoid overlapping suggestion calls.
- Improved JSON fence parsing for AI suggestion payloads wrapped in markdown code fences.
- Added window-existence guards on async completion callbacks for safer close-during-request behavior.

## [0.4.1] — 2026-05-08

### Changed

- Follow-up panel UX tightened: removed empty suggestion spacing and reduced overload from
  4 questions to 3.
- Follow-up suggestions now auto-fetch when guided questions appear, with clickable chips rendered
  only when suggestion data exists.
- Question labels are numbered for quicker scanning.

## [0.4.0] — 2026-05-08

### Added

- AI bounceback suggestions for guided follow-up fields via `Get AI suggestions`.
- Clickable suggestion chips that auto-fill each follow-up answer box.
- Persistent API usage calculator displayed in-app (total/session/success/fail counts).
- New local usage store: `usage_stats.json` under app data root.

### Changed

- Guided mode now supports optional extra API calls for suggestion generation.
- Gemini client includes a JSON suggestion utility for follow-up options.

## [0.3.0] — 2026-05-08

### Added

- Rule-based **Guided mode** that checks prompt context and asks follow-up questions before enhance.
- New follow-up engine module: `prompt_interrogator.py` with reusable detection and merge helpers.
- Guided actions: **Apply answers + Enhance** or **Skip and enhance now**.

### Changed

- `config.json` now stores `guided_mode` preference, so guided behavior persists between sessions.

## [0.2.1] — 2026-05-08

### Added

- Theme mode switcher (**light / dark / system**) in the header.
- Theme preference persisted to local `config.json` and restored on launch.

### Changed

- Theme switching now applies immediately (live preview) without restart.

## [0.2.0] — 2026-05-08

### Added

- New GUI dependency: **`customtkinter>=5`** for modern themed desktop components.
- Card-based layout refresh with visual hierarchy: header, credentials panel, input panel,
  output panel, and status strip.
- Centralized theme tokens in `ui_constants.py` for spacing, typography, and card styling.

### Changed

- UI migrated from standard `tkinter` widgets to **CustomTkinter** components while preserving
  prompt enhancement behavior, save-key flow, copy flow, and `Ctrl+Enter` shortcut.
- App version bumped to **0.2.0** in `pyproject.toml` and `intelliprompt.__version__`.

## [0.1.1] — 2026-05-08

### Changed

- Default Gemini REST model **`gemini-3.1-flash-lite`** (replacing **`gemini-2.5-flash`**) in `prompts.py`.

### Added

- UI shows **model in use** and the **resolved API key file path** (`config.json`) for clarity.
- **Copy enhanced prompt** button (clipboard QoL).

## [0.1.0] — 2026-05-08

### Added

- Desktop UI (**Intelliprompt**) using Python **tkinter**: API key field, prompt input,
  enhanced output, status line, **Ctrl+Enter** to enhance.
- Google **Gemini** `generateContent` integration via standard-library **HTTPS**
  (`urllib`), default model **`gemini-2.5-flash`** (configurable in source).
- Optional **plain JSON** local storage for API key under `%LOCALAPPDATA%\Intelliprompt\`,
  explicit **Save key** button and checkbox guidance.
- Rotating **file logs** under `%LOCALAPPDATA%\Intelliprompt\logs\`.
- **`build.bat`** / **`launch.bat`** for Windows using **uv**.

[AMENDED 2026-05-08]: Default REST model **`gemini-2.5-flash`** replaces early plan wording
(**`gemini-2.0-flash`**) after checking Google model docs (**2.0 Flash** deprecated).

<!-- First public tag URL can be added here when published. -->
