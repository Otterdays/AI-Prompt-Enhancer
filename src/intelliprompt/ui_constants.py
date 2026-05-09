"""Visual constants for ADHD/autism-friendly, low-clutter CustomTkinter layout.

Layout targets a slightly tighter default density so primary actions stay reachable without oversized chrome.
"""

WINDOW_TITLE = "Intelliprompt"

# Theme and shell (appearance default; semantic colors live in theme_engine.py as CTk pairs)
APPEARANCE_MODE = "light"
CARD_CORNER = 12
ENTRY_CORNER = 10
BUTTON_CORNER = 10
BUTTON_HEIGHT = 38
BUTTON_HEIGHT_SECONDARY = 30

# Layout — tuned for tighter cards while keeping readable line lengths.
MIN_WIDTH = 820
MIN_HEIGHT = 640
PAD_OUTER = 11
PAD_SECTION = 8
PAD_INNER = 6
WRAP_WIDTH = 740
INPUT_HEIGHT = 148
OUTPUT_HEIGHT = 188
CHIP_BTN_HEIGHT = 26

# Typography
FONT_SIZE = 13
FONT_SIZE_SMALL = 11
FONT_SIZE_TITLE = 20
FONT_SIZE_SUBTITLE = 11

# Status and copy text
STATUS_READY = "Ready."
STATUS_WORKING = "Working..."
STATUS_ERROR_PREFIX = "Error:"
STATUS_COPIED = "Enhanced prompt copied to clipboard."
STATUS_NOTHING_TO_COPY = "Nothing to copy — run Enhance first."
OUTPUT_STATS_EMPTY = "—"
STATUS_GUIDED_SHOWN = "Guided follow-up questions ready. Answer or skip."
STATUS_GUIDED_SKIP = "Skipped guided questions for this enhancement."
STATUS_SUGGESTIONS_LOADING = "Generating AI follow-up suggestions..."
STATUS_SUGGESTIONS_READY = "AI follow-up suggestions are ready."
STATUS_SUGGESTIONS_FAILED = "Could not load suggestion options."
STATUS_SHORTCUT_HINT = "Ctrl+Enter → Enhance"
STATUS_CLEARED_INPUT = "Input cleared."
STATUS_CLEARED_OUTPUT = "Output cleared."
STATUS_PASTED_INTO_INPUT = "Pasted clipboard into prompt."
STATUS_COPIED_INPUT = "Copied prompt to clipboard."
STATUS_USED_OUTPUT_AS_INPUT = "Loaded output into Your prompt."
STATUS_NOTHING_TO_USE_FROM_OUTPUT = "Nothing in output to load yet."

# Labels and buttons
APP_SUBTITLE = "Transform rough prompts into production-ready AI instructions."
LABEL_MODEL_IN_USE = "Model in use"
LABEL_API_KEY = "Google Gemini API key"
LABEL_KEY_SAVE_PATH = "API key save location (Save key writes this file)"
LABEL_INPUT = "Your prompt"
LABEL_OUTPUT = "Enhanced prompt"
LABEL_ENHANCE = "Enhance prompt"
LABEL_SAVE_HINT = (
    "'Save key' stores the key only on this PC in plain JSON. "
    "Uncheck and save to remove stored key."
)
CHECK_SAVE_KEY = "Save API key on this PC (plain file on disk)"
BTN_SAVE_KEY = "Save key"
CHECK_SHOW_KEY = "Show key"
BTN_COPY_OUTPUT = "Copy"
BTN_CLEAR_INPUT = "Clear"
BTN_PASTE_INPUT = "Paste"
BTN_COPY_INPUT = "Copy"
BTN_USE_OUTPUT_AS_INPUT = "Re-enhance →"
BTN_CLEAR_OUTPUT = "Clear"
CHECK_GUIDED_MODE = "Guided mode — answer follow-up questions before enhancing"
LABEL_GUIDED_TITLE = "Follow-up questions (optional)"
BTN_GUIDED_APPLY = "Apply answers + Enhance"
BTN_GUIDED_SKIP = "Skip and enhance now"
BTN_SUGGESTIONS = "Get AI suggestions"
LABEL_API_USAGE = "API usage"

LABEL_THEME_MODE = "Theme mode"
LABEL_UI_PALETTE = "Palette"
LABEL_ACCENT = "Accent"
STATUS_THEME_SAVED = "Appearance saved."
STATUS_PALETTE_APPLIED = "Color palette refreshed."
STATUS_ACCENT_SAVED = (
    "Accent palette saved — restart once if button colors look unchanged "
    "(CustomTkinter loads full chrome best on startup)."
)
THEME_MODES = ("light", "dark", "system")
BTN_COPY_CFG_PATH = "Copy config path"
STATUS_CFG_PATH_COPIED = "Config file path copied to clipboard."

# Enhancement modes
LABEL_ENHANCE_MODE = "Enhancement style"
ENHANCE_MODES = ("Concise", "Balanced", "Detailed")

# Auto-copy
CHECK_AUTO_COPY = "Auto-copy output to clipboard"

# History navigation
BTN_HISTORY_PREV = "←"
BTN_HISTORY_NEXT = "→"
HISTORY_LABEL_EMPTY = "No history"
STATUS_HISTORY_NAV = "Viewing history {pos}/{total}."
STATUS_HISTORY_BOUNDARY = "Already at {end} of history."
