"""Prompt templates and rendering helpers."""

from __future__ import annotations


def build_prompt(user_input: str, system: str | None = None) -> str:
    """Wrap user input with an optional system instruction."""
    if system:
        return f"{system.strip()}\n\n{user_input.strip()}"
    return user_input.strip()
