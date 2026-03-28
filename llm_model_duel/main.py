"""Core duel logic: run a prompt against two models and return structured results."""

from __future__ import annotations

import time
from dataclasses import dataclass

from .llm import generate
from .prompts import build_prompt


@dataclass
class DuelResult:
    model_a: str
    model_b: str
    prompt: str
    response_a: str
    response_b: str
    elapsed_a: float  # seconds
    elapsed_b: float  # seconds


def run_duel(
    model_a: str,
    model_b: str,
    prompt: str,
    system: str | None = None,
    base_url: str = "http://localhost:11434",
) -> DuelResult:
    """Query both models with the same prompt and return a DuelResult."""
    full_prompt = build_prompt(prompt, system)

    t0 = time.perf_counter()
    response_a = generate(model_a, full_prompt, base_url=base_url)
    elapsed_a = time.perf_counter() - t0

    t1 = time.perf_counter()
    response_b = generate(model_b, full_prompt, base_url=base_url)
    elapsed_b = time.perf_counter() - t1

    return DuelResult(
        model_a=model_a,
        model_b=model_b,
        prompt=full_prompt,
        response_a=response_a,
        response_b=response_b,
        elapsed_a=elapsed_a,
        elapsed_b=elapsed_b,
    )
