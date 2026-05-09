"""Rule-based prompt gap detector for guided follow-up questions."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FollowUpQuestion:
    key: str
    prompt: str
    hint: str


_RULES: tuple[tuple[str, FollowUpQuestion], ...] = (
    (
        "audience",
        FollowUpQuestion(
            key="audience",
            prompt="Who is the target audience for this output?",
            hint="e.g. beginner developer, PM, student",
        ),
    ),
    (
        "outcome",
        FollowUpQuestion(
            key="outcome",
            prompt="What exact outcome do you want from the AI?",
            hint="e.g. final email draft, bugfix patch, lesson plan",
        ),
    ),
    (
        "constraints",
        FollowUpQuestion(
            key="constraints",
            prompt="Any constraints or hard limits?",
            hint="e.g. no new deps, 1 page max, plain language",
        ),
    ),
    (
        "format",
        FollowUpQuestion(
            key="format",
            prompt="What output format should the AI follow?",
            hint="e.g. bullets, JSON, step-by-step checklist",
        ),
    ),
    (
        "tone",
        FollowUpQuestion(
            key="tone",
            prompt="Preferred tone or style?",
            hint="e.g. concise, technical, friendly, formal",
        ),
    ),
    (
        "examples",
        FollowUpQuestion(
            key="examples",
            prompt="Any examples or references to mimic/avoid?",
            hint="e.g. similar prompt or output sample",
        ),
    ),
)

_SIGNALS: dict[str, tuple[str, ...]] = {
    "audience": ("audience", "for ", "target", "reader", "user"),
    "outcome": ("output", "result", "deliverable", "goal", "want"),
    "constraints": ("must", "cannot", "constraint", "limit", "no "),
    "format": ("format", "json", "table", "bullet", "markdown"),
    "tone": ("tone", "style", "formal", "friendly", "concise"),
    "examples": ("example", "sample", "reference", "like this"),
}


def build_follow_up_questions(prompt_text: str, max_questions: int = 4) -> list[FollowUpQuestion]:
    """Return the first missing-context questions inferred from simple keyword rules."""
    text = prompt_text.lower()
    if not text.strip():
        return []

    selected: list[FollowUpQuestion] = []
    for key, question in _RULES:
        signals = _SIGNALS.get(key, ())
        if any(signal in text for signal in signals):
            continue
        selected.append(question)
        if len(selected) >= max_questions:
            break
    return selected


def merge_prompt_with_answers(
    base_prompt: str,
    questions: list[FollowUpQuestion],
    answers: dict[str, str],
) -> str:
    """Compose a richer prompt by appending answered follow-up context."""
    lines: list[str] = [base_prompt.strip(), "", "Additional context:"]
    added = False
    for q in questions:
        value = answers.get(q.key, "").strip()
        if not value:
            continue
        lines.append(f"- {q.key}: {value}")
        added = True
    if not added:
        return base_prompt.strip()
    return "\n".join(lines).strip()
