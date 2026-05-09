"""CustomTkinter UI - themed layout, guidance, and status."""

from __future__ import annotations

import logging
import threading
import tkinter as tk
from tkinter import messagebox

import customtkinter as ctk

from intelliprompt import __version__
from intelliprompt import ui_constants as U
from intelliprompt.api_usage import ApiUsageStore
from intelliprompt.config_store import load_config, save_config
from intelliprompt.gemini_client import (
    GeminiError,
    enhance_prompt,
    generate_followup_suggestions,
)
from intelliprompt.paths import config_path, ensure_app_dirs, usage_stats_path
from intelliprompt.prompt_interrogator import (
    FollowUpQuestion,
    build_follow_up_questions,
    merge_prompt_with_answers,
)
from intelliprompt.prompts import DEFAULT_GEMINI_MODEL

logger = logging.getLogger(__name__)


class IntellipromptTk(ctk.CTk):
    def __init__(self) -> None:
        super().__init__()
        self.title(f"{U.WINDOW_TITLE} v{__version__}")
        self.minsize(U.MIN_WIDTH, U.MIN_HEIGHT)
        self.configure(fg_color=U.WINDOW_BG)

        loaded = load_config(config_path())
        self._cfg_path = config_path()
        self._config = loaded
        self._busy = False

        self._api_var = tk.StringVar(value=loaded.api_key)
        self._save_var = tk.BooleanVar(value=bool(loaded.api_key))
        self._guided_mode_var = tk.BooleanVar(value=loaded.guided_mode)
        self._theme_var = tk.StringVar(value=loaded.appearance_mode)
        self._status_var = tk.StringVar(value=U.STATUS_READY)

        self._guided_questions: list[FollowUpQuestion] = []
        self._guided_entries: dict[str, ctk.CTkEntry] = {}
        self._guided_suggestion_rows: dict[str, ctk.CTkFrame] = {}
        self._guided_question_rows: dict[str, int] = {}
        self._guided_base_prompt = ""
        self._guided_token = 0
        self._suggestions_loading = False
        self._loading_modal: ctk.CTkToplevel | None = None

        self._usage_store = ApiUsageStore(usage_stats_path())
        self._session_calls = 0
        self._usage_label_var = tk.StringVar(value="")
        self._input_stats_var = tk.StringVar(value="0 words · 0 chars")
        self._show_key_var = tk.BooleanVar(value=False)

        root = ctk.CTkFrame(self, fg_color="transparent")
        root.pack(fill=tk.BOTH, expand=True)

        content = ctk.CTkScrollableFrame(root, fg_color="transparent")
        content.pack(fill=tk.BOTH, expand=True, padx=U.PAD_OUTER, pady=(U.PAD_OUTER, U.PAD_INNER))

        self._build_header(content)
        self._build_credentials_card(content)
        self._build_input_card(content)
        self._build_output_card(content)

        status_wrap = ctk.CTkFrame(root, fg_color="transparent")
        status_wrap.pack(fill=tk.X, padx=U.PAD_OUTER, pady=(0, U.PAD_OUTER))
        self._build_status_strip(status_wrap)
        self._refresh_usage_label()

    def _card(self, parent: ctk.CTkFrame) -> ctk.CTkFrame:
        return ctk.CTkFrame(
            parent,
            fg_color=U.CARD_BG,
            border_width=1,
            border_color=U.CARD_BORDER,
            corner_radius=U.CARD_CORNER,
        )

    def _build_header(self, root: ctk.CTkFrame) -> None:
        header = ctk.CTkFrame(root, fg_color="transparent")
        header.pack(fill=tk.X, pady=(0, U.PAD_SECTION))
        header.grid_columnconfigure(0, weight=1)

        top = ctk.CTkFrame(header, fg_color="transparent")
        top.grid(row=0, column=0, sticky="ew")
        top.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            top,
            text=U.WINDOW_TITLE,
            text_color=U.TEXT_MAIN,
            font=ctk.CTkFont(size=U.FONT_SIZE_TITLE, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        self._theme_picker = ctk.CTkSegmentedButton(
            top,
            values=list(U.THEME_MODES),
            command=self._on_theme_change,
            height=U.BUTTON_HEIGHT_SECONDARY,
        )
        self._theme_picker.grid(row=0, column=1, sticky="e", padx=(U.PAD_INNER, 0))
        self._theme_picker.set(self._theme_var.get())

        ctk.CTkLabel(
            header,
            text=U.APP_SUBTITLE,
            text_color=U.TEXT_MUTED,
            font=ctk.CTkFont(size=U.FONT_SIZE_SUBTITLE),
            wraplength=U.WRAP_WIDTH,
            justify="left",
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        ctk.CTkLabel(
            header,
            textvariable=self._usage_label_var,
            text_color=U.TEXT_MUTED,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
            wraplength=U.WRAP_WIDTH,
            justify="left",
        ).grid(row=2, column=0, sticky="w", pady=(2, 0))

    def _build_credentials_card(self, root: ctk.CTkFrame) -> None:
        card = self._card(root)
        card.pack(fill=tk.X, pady=(0, U.PAD_SECTION))
        card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            card,
            text=U.LABEL_API_KEY,
            text_color=U.TEXT_MAIN,
            font=ctk.CTkFont(size=U.FONT_SIZE, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=U.PAD_OUTER, pady=(U.PAD_OUTER, 4))

        self._key_entry = ctk.CTkEntry(
            card,
            textvariable=self._api_var,
            show="*",
            corner_radius=U.ENTRY_CORNER,
            height=U.BUTTON_HEIGHT_SECONDARY,
        )
        self._key_entry.grid(row=1, column=0, sticky="ew", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))

        actions = ctk.CTkFrame(card, fg_color="transparent")
        actions.grid(row=2, column=0, sticky="ew", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))
        actions.grid_columnconfigure(2, weight=1)

        ctk.CTkCheckBox(
            actions,
            text=U.CHECK_SAVE_KEY,
            variable=self._save_var,
            text_color=U.TEXT_MAIN,
            checkbox_height=18,
            checkbox_width=18,
        ).grid(row=0, column=0, sticky="w")

        ctk.CTkCheckBox(
            actions,
            text=U.CHECK_SHOW_KEY,
            variable=self._show_key_var,
            command=self._on_toggle_key_visibility,
            text_color=U.TEXT_MAIN,
            checkbox_height=18,
            checkbox_width=18,
        ).grid(row=0, column=1, sticky="w", padx=(U.PAD_INNER, 0))

        ctk.CTkButton(
            actions,
            text=U.BTN_SAVE_KEY,
            command=self._on_save_key,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
        ).grid(row=0, column=3, sticky="e", padx=(U.PAD_INNER, 0))

        ctk.CTkLabel(
            card,
            text=U.LABEL_SAVE_HINT,
            text_color=U.TEXT_MUTED,
            wraplength=U.WRAP_WIDTH,
            justify="left",
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        ).grid(row=3, column=0, sticky="w", padx=U.PAD_OUTER, pady=(0, 3))

        ctk.CTkLabel(
            card,
            text=f"{U.LABEL_KEY_SAVE_PATH}: {self._cfg_path.resolve()}",
            text_color=U.TEXT_MUTED,
            wraplength=U.WRAP_WIDTH,
            justify="left",
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        ).grid(row=4, column=0, sticky="w", padx=U.PAD_OUTER, pady=(0, U.PAD_OUTER))

    def _build_input_card(self, root: ctk.CTkFrame) -> None:
        card = self._card(root)
        card.pack(fill=tk.BOTH, expand=True, pady=(0, U.PAD_SECTION))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            card,
            text=U.LABEL_INPUT,
            text_color=U.TEXT_MAIN,
            font=ctk.CTkFont(size=U.FONT_SIZE, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=U.PAD_OUTER, pady=(U.PAD_OUTER, 4))

        self._input = ctk.CTkTextbox(
            card,
            height=U.INPUT_HEIGHT,
            wrap="word",
            corner_radius=U.ENTRY_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE),
        )
        self._input.grid(row=1, column=0, sticky="nswe", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))
        self._input.bind("<Control-Return>", self._on_enhance_event)
        self._input.bind("<KeyRelease>", lambda _e: self._refresh_input_stats())
        self._input.bind("<ButtonRelease-1>", lambda _e: self._refresh_input_stats())
        self._schedule_input_stats_refresh()

        toolbar = ctk.CTkFrame(card, fg_color="transparent")
        toolbar.grid(row=2, column=0, sticky="ew", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))
        toolbar.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            toolbar,
            textvariable=self._input_stats_var,
            text_color=U.TEXT_MUTED,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        ).grid(row=0, column=0, sticky="w")

        tb_btns = ctk.CTkFrame(toolbar, fg_color="transparent")
        tb_btns.grid(row=0, column=1, sticky="e")
        self._btn_clear_input = ctk.CTkButton(
            tb_btns,
            text=U.BTN_CLEAR_INPUT,
            command=self._on_clear_input,
            height=U.BUTTON_HEIGHT_SECONDARY,
            width=72,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._btn_clear_input.pack(side=tk.LEFT, padx=(2, 0))
        self._btn_paste_input = ctk.CTkButton(
            tb_btns,
            text=U.BTN_PASTE_INPUT,
            command=self._on_paste_into_input,
            height=U.BUTTON_HEIGHT_SECONDARY,
            width=72,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._btn_paste_input.pack(side=tk.LEFT, padx=(4, 0))
        self._btn_copy_input = ctk.CTkButton(
            tb_btns,
            text=U.BTN_COPY_INPUT,
            command=self._on_copy_input,
            height=U.BUTTON_HEIGHT_SECONDARY,
            width=88,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._btn_copy_input.pack(side=tk.LEFT, padx=(4, 0))

        ctk.CTkCheckBox(
            card,
            text=U.CHECK_GUIDED_MODE,
            variable=self._guided_mode_var,
            command=self._on_toggle_guided_mode,
            text_color=U.TEXT_MAIN,
            checkbox_height=18,
            checkbox_width=18,
        ).grid(row=3, column=0, sticky="w", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))

        self._guided_panel = ctk.CTkFrame(
            card,
            fg_color=U.CARD_BG,
            border_width=1,
            border_color=U.CARD_BORDER,
            corner_radius=U.CARD_CORNER,
        )
        self._guided_panel.grid(row=4, column=0, sticky="ew", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))
        self._guided_panel.grid_columnconfigure(0, weight=1)
        self._guided_panel.grid_remove()

        guided_header = ctk.CTkFrame(self._guided_panel, fg_color="transparent")
        guided_header.grid(row=0, column=0, sticky="ew", padx=U.PAD_INNER, pady=(U.PAD_INNER, 4))
        guided_header.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(
            guided_header,
            text=U.LABEL_GUIDED_TITLE,
            text_color=U.TEXT_MAIN,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL, weight="bold"),
        ).grid(row=0, column=0, sticky="w")

        self._guided_suggest_btn = ctk.CTkButton(
            guided_header,
            text=U.BTN_SUGGESTIONS,
            command=self._on_fetch_suggestions,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._guided_suggest_btn.grid(row=0, column=1, sticky="e", padx=(U.PAD_INNER, 0))

        self._guided_questions_frame = ctk.CTkFrame(self._guided_panel, fg_color="transparent")
        self._guided_questions_frame.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=U.PAD_INNER,
            pady=(0, U.PAD_INNER),
        )
        self._guided_questions_frame.grid_columnconfigure(0, weight=1)

        guided_actions = ctk.CTkFrame(self._guided_panel, fg_color="transparent")
        guided_actions.grid(row=2, column=0, sticky="ew", padx=U.PAD_INNER, pady=(0, U.PAD_INNER))
        guided_actions.grid_columnconfigure((0, 1), weight=1)

        self._guided_apply_btn = ctk.CTkButton(
            guided_actions,
            text=U.BTN_GUIDED_APPLY,
            command=self._on_guided_apply,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._guided_apply_btn.grid(row=0, column=0, sticky="ew", padx=(0, 4))

        self._guided_skip_btn = ctk.CTkButton(
            guided_actions,
            text=U.BTN_GUIDED_SKIP,
            command=self._on_guided_skip,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._guided_skip_btn.grid(row=0, column=1, sticky="ew", padx=(4, 0))

        self._enhance_btn = ctk.CTkButton(
            card,
            text=U.LABEL_ENHANCE,
            command=self._on_enhance,
            height=U.BUTTON_HEIGHT,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE, weight="bold"),
        )
        self._enhance_btn.grid(row=5, column=0, sticky="ew", padx=U.PAD_OUTER, pady=(0, U.PAD_OUTER))

    def _build_output_card(self, root: ctk.CTkFrame) -> None:
        card = self._card(root)
        card.pack(fill=tk.BOTH, expand=True, pady=(0, U.PAD_SECTION))
        card.grid_columnconfigure(0, weight=1)
        card.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(
            card,
            text=U.LABEL_OUTPUT,
            text_color=U.TEXT_MAIN,
            font=ctk.CTkFont(size=U.FONT_SIZE, weight="bold"),
        ).grid(row=0, column=0, sticky="w", padx=U.PAD_OUTER, pady=(U.PAD_OUTER, 4))

        self._output = ctk.CTkTextbox(
            card,
            height=U.OUTPUT_HEIGHT,
            wrap="word",
            corner_radius=U.ENTRY_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE),
        )
        self._output.grid(row=1, column=0, sticky="nswe", padx=U.PAD_OUTER, pady=(0, U.PAD_INNER))
        self._output.configure(state="disabled")

        out_row = ctk.CTkFrame(card, fg_color="transparent")
        out_row.grid(row=2, column=0, sticky="ew", padx=U.PAD_OUTER, pady=(0, U.PAD_OUTER))
        out_row.grid_columnconfigure((0, 1, 2), weight=1)
        self._btn_copy_output = ctk.CTkButton(
            out_row,
            text=U.BTN_COPY_OUTPUT,
            command=self._on_copy_output,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._btn_copy_output.grid(row=0, column=0, sticky="ew", padx=(0, 4))
        self._btn_use_output_as_input = ctk.CTkButton(
            out_row,
            text=U.BTN_USE_OUTPUT_AS_INPUT,
            command=self._on_use_output_as_input,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._btn_use_output_as_input.grid(row=0, column=1, sticky="ew", padx=(4, 4))
        self._btn_clear_output = ctk.CTkButton(
            out_row,
            text=U.BTN_CLEAR_OUTPUT,
            command=self._on_clear_output,
            height=U.BUTTON_HEIGHT_SECONDARY,
            corner_radius=U.BUTTON_CORNER,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        )
        self._btn_clear_output.grid(row=0, column=2, sticky="ew", padx=(4, 0))

    def _build_status_strip(self, root: ctk.CTkFrame) -> None:
        bar = ctk.CTkFrame(root, fg_color="transparent")
        bar.pack(fill=tk.X)
        self._status_label = ctk.CTkLabel(
            bar,
            textvariable=self._status_var,
            text_color=U.TEXT_MUTED,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
            anchor="w",
        )
        self._status_label.pack(side=tk.LEFT, fill=tk.X, expand=True, anchor="w")
        ctk.CTkLabel(
            bar,
            text=U.STATUS_SHORTCUT_HINT,
            text_color=U.TEXT_MUTED,
            font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
        ).pack(side=tk.RIGHT, anchor="e", padx=(U.PAD_INNER, 0))

    def _set_status(self, text: str, is_error: bool = False) -> None:
        self._status_var.set(text)
        if is_error:
            self._status_label.configure(text_color=U.STATUS_ERROR)
        elif text in (U.STATUS_COPIED, U.STATUS_COPIED_INPUT):
            self._status_label.configure(text_color=U.STATUS_OK)
        else:
            self._status_label.configure(text_color=U.TEXT_MUTED)

    def _set_output(self, text: str) -> None:
        self._output.configure(state="normal")
        self._output.delete("1.0", tk.END)
        self._output.insert(tk.END, text)
        self._output.configure(state="disabled")

    def _get_input_text(self) -> str:
        return self._input.get("1.0", tk.END)

    def _get_output_text(self) -> str:
        self._output.configure(state="normal")
        try:
            return self._output.get("1.0", tk.END).strip()
        finally:
            self._output.configure(state="disabled")

    def _record_api_result(self, success: bool) -> None:
        try:
            self._session_calls += 1
            self._usage_store.record_call(success)
            self._refresh_usage_label()
        except OSError as exc:
            logger.warning("Could not persist API usage stats: %s", exc)

    def _refresh_usage_label(self) -> None:
        usage = self._usage_store.snapshot()
        self._usage_label_var.set(
            f"{DEFAULT_GEMINI_MODEL} · {U.LABEL_API_USAGE} total {usage.total_calls} | "
            f"session {self._session_calls} | ok {usage.successful_calls} | fail {usage.failed_calls}"
        )

    def _schedule_input_stats_refresh(self) -> None:
        self.after_idle(self._refresh_input_stats)

    def _refresh_input_stats(self) -> None:
        raw = self._input.get("1.0", "end-1c")
        stripped = raw.strip()
        words = len(stripped.split()) if stripped else 0
        chars = len(raw)
        self._input_stats_var.set(f"{words} words · {chars} chars")

    def _on_toggle_key_visibility(self) -> None:
        self._key_entry.configure(show="" if self._show_key_var.get() else "*")

    def _set_secondary_controls_enabled(self, enabled: bool) -> None:
        state = tk.NORMAL if enabled else tk.DISABLED
        for btn in (
            self._btn_clear_input,
            self._btn_paste_input,
            self._btn_copy_input,
            self._btn_copy_output,
            self._btn_use_output_as_input,
            self._btn_clear_output,
        ):
            btn.configure(state=state)

    def _on_clear_input(self) -> None:
        self._input.delete("1.0", tk.END)
        self._refresh_input_stats()
        self._set_status(U.STATUS_CLEARED_INPUT)

    def _on_paste_into_input(self) -> None:
        try:
            clip = self.clipboard_get()
        except tk.TclError as exc:
            logger.warning("Clipboard read failed: %s", exc)
            self._set_status(f"{U.STATUS_ERROR_PREFIX} clipboard unavailable.", is_error=True)
            return
        if not clip:
            return
        self._input.insert(tk.INSERT, clip)
        self._refresh_input_stats()
        self._set_status(U.STATUS_PASTED_INTO_INPUT)

    def _on_copy_input(self) -> None:
        text = self._input.get("1.0", "end-1c").strip()
        if not text:
            self._set_status(f"{U.STATUS_ERROR_PREFIX} Nothing to copy in Your prompt.", is_error=True)
            return
        try:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.update_idletasks()
        except tk.TclError as exc:
            logger.warning("Clipboard copy failed: %s", exc)
            self._set_status(f"{U.STATUS_ERROR_PREFIX} could not copy (clipboard).", is_error=True)
            return
        self._set_status(U.STATUS_COPIED_INPUT)

    def _on_clear_output(self) -> None:
        self._set_output("")
        self._set_status(U.STATUS_CLEARED_OUTPUT)

    def _on_use_output_as_input(self) -> None:
        text = self._get_output_text()
        if not text:
            self._set_status(U.STATUS_NOTHING_TO_USE_FROM_OUTPUT, is_error=True)
            return
        self._input.delete("1.0", tk.END)
        self._input.insert("1.0", text)
        self._refresh_input_stats()
        self._set_status(U.STATUS_USED_OUTPUT_AS_INPUT)

    def _on_copy_output(self) -> None:
        text = self._get_output_text()
        if not text:
            self._set_status(U.STATUS_NOTHING_TO_COPY, is_error=True)
            return
        try:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.update_idletasks()
        except tk.TclError as exc:
            logger.warning("Clipboard copy failed: %s", exc)
            self._set_status(f"{U.STATUS_ERROR_PREFIX} could not copy (clipboard).", is_error=True)
            return
        self._set_status(U.STATUS_COPIED)

    def _on_save_key(self) -> None:
        key = self._api_var.get().strip()
        try:
            if self._save_var.get():
                self._config.api_key = key
                self._save_current_config()
                self._set_status("Saved API key locally.")
                logger.info("Config saved (key length=%s)", len(key))
            else:
                self._config.api_key = ""
                self._save_current_config()
                self._set_status("Removed stored API key.")
                logger.info("Config cleared")
        except OSError as exc:
            logger.exception("Failed to save config: %s", exc)
            messagebox.showerror(U.WINDOW_TITLE, f"Could not save settings:\n{exc}")
            self._set_status(f"{U.STATUS_ERROR_PREFIX} could not save settings.", is_error=True)

    def _on_toggle_guided_mode(self) -> None:
        self._config.guided_mode = self._guided_mode_var.get()
        try:
            self._save_current_config()
        except OSError as exc:
            logger.exception("Failed to persist guided mode: %s", exc)
            self._set_status(f"{U.STATUS_ERROR_PREFIX} could not save guided mode.", is_error=True)
            return
        if not self._guided_mode_var.get():
            self._hide_guided_panel()

    def _save_current_config(self) -> None:
        save_config(self._cfg_path, self._config)

    def _show_guided_panel(self, prompt_text: str, questions: list[FollowUpQuestion]) -> None:
        self._guided_token += 1
        self._guided_base_prompt = prompt_text
        self._guided_questions = questions
        self._guided_entries.clear()
        self._guided_suggestion_rows.clear()
        self._guided_question_rows.clear()
        for child in self._guided_questions_frame.winfo_children():
            child.destroy()

        row = 0
        total = len(questions)
        for idx, question in enumerate(questions, start=1):
            ctk.CTkLabel(
                self._guided_questions_frame,
                text=f"{idx}. {question.prompt}",
                text_color=U.TEXT_MAIN,
                anchor="w",
                justify="left",
                wraplength=U.WRAP_WIDTH,
                font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
            ).grid(row=row, column=0, sticky="w", pady=(0, 2))
            row += 1

            entry = ctk.CTkEntry(
                self._guided_questions_frame,
                placeholder_text=question.hint,
                corner_radius=U.ENTRY_CORNER,
                height=U.BUTTON_HEIGHT_SECONDARY,
            )
            entry.grid(
                row=row,
                column=0,
                sticky="ew",
                pady=(0, U.PAD_INNER if idx < total else 6),
            )
            self._guided_entries[question.key] = entry
            row += 1
            # Reserve this row for suggestion chips so later questions are not placed here.
            self._guided_question_rows[question.key] = row
            row += 1

        self._guided_panel.grid()
        self._set_status(U.STATUS_GUIDED_SHOWN)
        # Auto-fetch suggestion chips so the user gets immediate options.
        self._on_fetch_suggestions()

    def _hide_guided_panel(self) -> None:
        self._guided_token += 1
        self._suggestions_loading = False
        self._hide_loading_modal()
        self._guided_panel.grid_remove()
        self._guided_entries.clear()
        self._guided_suggestion_rows.clear()
        self._guided_question_rows.clear()
        self._guided_questions = []
        self._guided_base_prompt = ""

    def _apply_suggestion(self, key: str, value: str) -> None:
        entry = self._guided_entries.get(key)
        if not entry:
            return
        entry.delete(0, tk.END)
        entry.insert(0, value)

    def _render_suggestions(self, suggestions: dict[str, list[str]]) -> None:
        for row in self._guided_suggestion_rows.values():
            for child in row.winfo_children():
                child.destroy()
            row.grid_remove()

        for key, values in suggestions.items():
            if key not in self._guided_question_rows:
                continue
            row = self._guided_suggestion_rows.get(key)
            if row is None:
                row = ctk.CTkFrame(self._guided_questions_frame, fg_color="transparent")
                self._guided_suggestion_rows[key] = row
            row.grid(
                row=self._guided_question_rows[key],
                column=0,
                sticky="ew",
                pady=(0, U.PAD_INNER),
            )
            for idx in range(3):
                row.grid_columnconfigure(idx, weight=1)
            for idx, value in enumerate(values[:3]):
                ctk.CTkButton(
                    row,
                    text=value,
                    command=lambda k=key, v=value: self._apply_suggestion(k, v),
                    height=U.CHIP_BTN_HEIGHT,
                    corner_radius=U.BUTTON_CORNER,
                    font=ctk.CTkFont(size=U.FONT_SIZE_SMALL),
                ).grid(row=0, column=idx, sticky="ew", padx=(0 if idx == 0 else 4, 0))

    def _on_fetch_suggestions(self) -> None:
        if self._busy or self._suggestions_loading or not self._guided_questions:
            return
        api_key = self._api_var.get().strip()
        if not api_key:
            self._set_status(f"{U.STATUS_ERROR_PREFIX} Paste your Gemini API key first.", is_error=True)
            return

        panel_token = self._guided_token
        self._suggestions_loading = True
        self._guided_suggest_btn.configure(state="disabled")
        self._set_status(U.STATUS_SUGGESTIONS_LOADING)
        self._show_loading_modal("Getting AI suggestion options...")

        def worker() -> None:
            try:
                suggestions = generate_followup_suggestions(
                    api_key=api_key,
                    base_prompt=self._guided_base_prompt,
                    question_keys=[q.key for q in self._guided_questions],
                )
                self._record_api_result(True)
                self.after(0, lambda s=suggestions, t=panel_token: self._finish_suggestions_ok(t, s))
            except GeminiError as exc:
                self._record_api_result(False)
                self.after(0, lambda m=str(exc), t=panel_token: self._finish_suggestions_err(t, m))
            except Exception:
                self._record_api_result(False)
                logger.exception("Unexpected suggestion generation error")
                self.after(0, lambda t=panel_token: self._finish_suggestions_err(t, U.STATUS_SUGGESTIONS_FAILED))

        threading.Thread(target=worker, daemon=True).start()

    def _finish_suggestions_ok(self, panel_token: int, suggestions: dict[str, list[str]]) -> None:
        if not self.winfo_exists():
            return
        if panel_token != self._guided_token:
            self._hide_loading_modal()
            return
        self._suggestions_loading = False
        self._hide_loading_modal()
        self._guided_suggest_btn.configure(state="normal")
        self._render_suggestions(suggestions)
        self._set_status(U.STATUS_SUGGESTIONS_READY)

    def _finish_suggestions_err(self, panel_token: int, message: str) -> None:
        if not self.winfo_exists():
            return
        if panel_token != self._guided_token:
            self._hide_loading_modal()
            return
        self._suggestions_loading = False
        self._hide_loading_modal()
        self._guided_suggest_btn.configure(state="normal")
        self._set_status(f"{U.STATUS_ERROR_PREFIX} {message}", is_error=True)

    def _show_loading_modal(self, text: str) -> None:
        if self._loading_modal is not None and self._loading_modal.winfo_exists():
            return
        modal = ctk.CTkToplevel(self)
        modal.title(U.WINDOW_TITLE)
        modal.transient(self)
        modal.resizable(False, False)
        modal.geometry("360x120")
        modal.protocol("WM_DELETE_WINDOW", lambda: None)
        modal.grab_set()
        self._loading_modal = modal

        wrap = ctk.CTkFrame(modal, fg_color="transparent")
        wrap.pack(fill=tk.BOTH, expand=True, padx=16, pady=16)
        ctk.CTkLabel(
            wrap,
            text=text,
            text_color=U.TEXT_MAIN,
            font=ctk.CTkFont(size=U.FONT_SIZE, weight="bold"),
        ).pack(anchor="center", pady=(4, 8))
        bar = ctk.CTkProgressBar(wrap, mode="indeterminate")
        bar.pack(fill=tk.X, padx=8)
        bar.start()

    def _hide_loading_modal(self) -> None:
        if self._loading_modal is None:
            return
        try:
            if self._loading_modal.winfo_exists():
                self._loading_modal.grab_release()
                self._loading_modal.destroy()
        except tk.TclError:
            pass
        self._loading_modal = None

    def _on_guided_apply(self) -> None:
        if self._busy or not self._guided_questions:
            return
        answers = {k: e.get().strip() for k, e in self._guided_entries.items()}
        merged_prompt = merge_prompt_with_answers(self._guided_base_prompt, self._guided_questions, answers)
        self._hide_guided_panel()
        self._start_enhance(self._api_var.get().strip(), merged_prompt)

    def _on_guided_skip(self) -> None:
        if self._busy or not self._guided_base_prompt:
            return
        base_prompt = self._guided_base_prompt
        self._hide_guided_panel()
        self._set_status(U.STATUS_GUIDED_SKIP)
        self._start_enhance(self._api_var.get().strip(), base_prompt)

    def _on_theme_change(self, value: str) -> None:
        mode = value.strip().lower()
        if mode not in U.THEME_MODES:
            return
        ctk.set_appearance_mode(mode)
        self._theme_var.set(mode)
        self._config.appearance_mode = mode
        try:
            self._save_current_config()
        except OSError as exc:
            logger.exception("Failed to persist theme mode: %s", exc)
            self._set_status(f"{U.STATUS_ERROR_PREFIX} could not save theme preference.", is_error=True)
            return
        self._set_status(U.STATUS_THEME_SAVED)

    def _on_enhance_event(self, _event: object) -> str:
        self._on_enhance()
        return "break"

    def _finish_ok(self, text: str) -> None:
        if not self.winfo_exists():
            return
        self._busy = False
        self._enhance_btn.configure(state="normal")
        self._guided_apply_btn.configure(state="normal")
        self._guided_skip_btn.configure(state="normal")
        self._guided_suggest_btn.configure(state="normal")
        self._set_secondary_controls_enabled(True)
        self._set_output(text)
        self._set_status(U.STATUS_READY)

    def _finish_err(self, message: str) -> None:
        if not self.winfo_exists():
            return
        self._busy = False
        self._enhance_btn.configure(state="normal")
        self._guided_apply_btn.configure(state="normal")
        self._guided_skip_btn.configure(state="normal")
        self._guided_suggest_btn.configure(state="normal")
        self._set_secondary_controls_enabled(True)
        self._set_status(f"{U.STATUS_ERROR_PREFIX} {message}", is_error=True)

    def _on_enhance(self) -> None:
        if self._busy:
            return
        api_key = self._api_var.get().strip()
        user_text = self._get_input_text()
        if not api_key:
            self._set_status(f"{U.STATUS_ERROR_PREFIX} Paste your Gemini API key first.", is_error=True)
            return
        if not user_text.strip():
            self._set_status(f"{U.STATUS_ERROR_PREFIX} Enter text in Your prompt.", is_error=True)
            return

        if self._guided_mode_var.get():
            questions = build_follow_up_questions(user_text, max_questions=3)
            if questions:
                self._show_guided_panel(user_text, questions)
                return
        self._hide_guided_panel()
        self._start_enhance(api_key, user_text)

    def _start_enhance(self, api_key: str, user_text: str) -> None:
        self._busy = True
        self._enhance_btn.configure(state="disabled")
        self._guided_apply_btn.configure(state="disabled")
        self._guided_skip_btn.configure(state="disabled")
        self._guided_suggest_btn.configure(state="disabled")
        self._set_secondary_controls_enabled(False)
        self._set_status(U.STATUS_WORKING)

        def worker() -> None:
            try:
                result = enhance_prompt(api_key, user_text)
                self._record_api_result(True)
                self.after(0, lambda r=result: self._finish_ok(r))
            except GeminiError as exc:
                self._record_api_result(False)
                self.after(0, lambda m=str(exc): self._finish_err(m))
            except Exception:
                self._record_api_result(False)
                logger.exception("Unexpected error during enhancement")
                self.after(0, lambda: self._finish_err("Something went wrong. See the log file for details."))

        threading.Thread(target=worker, daemon=True).start()


def run_app() -> None:
    ensure_app_dirs()
    loaded = load_config(config_path())
    appearance_mode = loaded.appearance_mode or U.APPEARANCE_MODE
    if appearance_mode not in U.THEME_MODES:
        appearance_mode = U.APPEARANCE_MODE
    ctk.set_appearance_mode(appearance_mode)
    ctk.set_default_color_theme(U.COLOR_THEME)
    app = IntellipromptTk()
    app.mainloop()