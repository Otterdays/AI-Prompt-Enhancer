"""Gemini REST client using only the Python standard library."""

from __future__ import annotations

import json
import logging
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

from intelliprompt.prompts import DEFAULT_GEMINI_MODEL, ENHANCEMENT_MODES, SYSTEM_INSTRUCTION

logger = logging.getLogger(__name__)

GEMINI_REST_HOST = "generativelanguage.googleapis.com"


class GeminiError(Exception):
    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code


def _truncate(text: str, limit: int = 2000) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + "…(truncated)"


def _parse_error_body(body: bytes) -> str:
    try:
        data = json.loads(body.decode("utf-8", errors="replace"))
        err = data.get("error") if isinstance(data, dict) else None
        if isinstance(err, dict):
            msg = err.get("message")
            if isinstance(msg, str) and msg.strip():
                return msg.strip()
    except (json.JSONDecodeError, UnicodeError):
        pass
    return "Request failed."


def _extract_text_from_response(data: dict) -> str:
    candidates = data.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        raise GeminiError("No response candidates returned.", None)
    first = candidates[0]
    if not isinstance(first, dict):
        raise GeminiError("Malformed response.", None)
    content = first.get("content")
    if not isinstance(content, dict):
        raise GeminiError("Malformed response: missing content.", None)
    parts = content.get("parts")
    if not isinstance(parts, list):
        raise GeminiError("Malformed response: missing parts.", None)
    chunks: list[str] = []
    for part in parts:
        if isinstance(part, dict) and isinstance(part.get("text"), str):
            chunks.append(part["text"])
    result = "".join(chunks).strip()
    if not result:
        raise GeminiError("Empty model response.", None)
    return result


def _extract_json_from_text(raw_text: str) -> dict[str, Any]:
    text = raw_text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        text = "\n".join(lines).strip()
    start = text.find("{")
    end = text.rfind("}")
    if start < 0 or end <= start:
        raise GeminiError("Could not parse JSON suggestion payload.")
    chunk = text[start : end + 1]
    parsed = json.loads(chunk)
    if not isinstance(parsed, dict):
        raise GeminiError("Suggestion payload must be an object.")
    return parsed


def _call_generate_content(api_key: str, payload: dict[str, Any]) -> str:
    key = api_key.strip()
    if not key:
        raise GeminiError("API key is empty.")
    model = DEFAULT_GEMINI_MODEL
    encoded_key = urllib.parse.urlencode({"key": key})
    url = f"https://{GEMINI_REST_HOST}/v1beta/models/{model}:generateContent?{encoded_key}"
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(  # noqa: S310 - URL is Gemini API endpoint only
        url,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json"},
    )
    logger.info("Calling Gemini model=%s key_len=%s", model, len(key))
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as exc:
        err_body = exc.read() if exc.fp else b""
        msg = _parse_error_body(err_body)
        logger.error(
            "Gemini HTTP error %s: %s body=%s",
            exc.code,
            msg,
            _truncate(err_body.decode("utf-8", errors="replace")),
        )
        raise GeminiError(msg, exc.code) from exc
    except urllib.error.URLError as exc:
        logger.exception("Gemini network error: %s", exc)
        raise GeminiError(f"Network error: {exc.reason}") from exc
    except TimeoutError as exc:
        logger.error("Gemini request timed out")
        raise GeminiError("Request timed out. Try again.") from exc
    except OSError as exc:
        logger.exception("Gemini OS/network error: %s", exc)
        raise GeminiError(f"Network error: {exc}") from exc

    try:
        data = json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError as exc:
        logger.error("Bad JSON from Gemini: %s", _truncate(raw.decode("utf-8", errors="replace")))
        raise GeminiError("Invalid response from the API.") from exc
    if not isinstance(data, dict):
        raise GeminiError("Unexpected response shape.")
    return _extract_text_from_response(data)


def enhance_prompt(api_key: str, user_prompt: str, mode: str = "Balanced") -> str:
    """Call Gemini generateContent and return improved prompt text."""
    key = api_key.strip()
    if not key:
        raise GeminiError("API key is empty.")

    cleaned_user = user_prompt.strip()
    if not cleaned_user:
        raise GeminiError("Enter a prompt to enhance.")

    suffix = ENHANCEMENT_MODES.get(mode, "")
    instruction = SYSTEM_INSTRUCTION + suffix

    payload = {
        "systemInstruction": {"parts": [{"text": instruction}]},
        "contents": [{"role": "user", "parts": [{"text": cleaned_user}]}],
    }
    return _call_generate_content(key, payload)


def generate_followup_suggestions(
    api_key: str,
    base_prompt: str,
    question_keys: list[str],
) -> dict[str, list[str]]:
    """Return option suggestions per follow-up key."""
    if not question_keys:
        return {}
    clean_prompt = base_prompt.strip()
    if not clean_prompt:
        raise GeminiError("Prompt is empty.")
    keys_csv = ", ".join(question_keys)
    instruction = (
        "Create concise follow-up answer options for the user prompt. "
        "Return strict JSON object where each key maps to an array of 3 short option strings."
    )
    payload = {
        "systemInstruction": {"parts": [{"text": instruction}]},
        "contents": [
            {
                "role": "user",
                "parts": [
                    {
                        "text": (
                            f"Prompt:\n{clean_prompt}\n\n"
                            f"Follow-up keys: {keys_csv}\n"
                            "Return format example:\n"
                            '{"audience":["dev team","small business owner","college student"]}'
                        )
                    }
                ],
            }
        ],
    }
    raw_text = _call_generate_content(api_key, payload)
    parsed = _extract_json_from_text(raw_text)
    result: dict[str, list[str]] = {}
    for key in question_keys:
        values = parsed.get(key)
        if not isinstance(values, list):
            continue
        clean_values = [str(v).strip() for v in values if str(v).strip()]
        if clean_values:
            result[key] = clean_values[:3]
    return result
