"""Ollama HTTP client for streaming and non-streaming completions."""

from __future__ import annotations

import httpx

DEFAULT_BASE_URL = "http://localhost:11434"


def generate(
    model: str,
    prompt: str,
    base_url: str = DEFAULT_BASE_URL,
    timeout: float = 120.0,
) -> str:
    """Send a prompt to an Ollama model and return the full response text."""
    url = f"{base_url.rstrip('/')}/api/generate"
    payload = {"model": model, "prompt": prompt, "stream": False}
    try:
        response = httpx.post(url, json=payload, timeout=timeout)
        response.raise_for_status()
        return response.json().get("response", "")
    except httpx.ConnectError:
        raise ConnectionError(
            f"Cannot connect to Ollama at {base_url}. "
            "Make sure `ollama serve` is running."
        )
    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Ollama returned HTTP {exc.response.status_code}: {exc.response.text}"
        ) from exc


def list_models(base_url: str = DEFAULT_BASE_URL) -> list[str]:
    """Return names of locally available Ollama models."""
    url = f"{base_url.rstrip('/')}/api/tags"
    try:
        response = httpx.get(url, timeout=10.0)
        response.raise_for_status()
        return [m["name"] for m in response.json().get("models", [])]
    except httpx.ConnectError:
        raise ConnectionError(
            f"Cannot connect to Ollama at {base_url}. "
            "Make sure `ollama serve` is running."
        )
