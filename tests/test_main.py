"""Unit tests for llm-model-duel core logic."""

from unittest.mock import patch

import pytest

from llm_model_duel.main import DuelResult, run_duel
from llm_model_duel.prompts import build_prompt

# ---------------------------------------------------------------------------
# Prompt builder
# ---------------------------------------------------------------------------

def test_build_prompt_no_system():
    result = build_prompt("Hello, world")
    assert result == "Hello, world"


def test_build_prompt_with_system():
    result = build_prompt("What is 2+2?", system="You are a math tutor.")
    assert result.startswith("You are a math tutor.")
    assert "What is 2+2?" in result


def test_build_prompt_strips_whitespace():
    result = build_prompt("  hello  ", system="  system  ")
    assert not result.startswith(" ")
    assert not result.endswith(" ")


# ---------------------------------------------------------------------------
# DuelResult dataclass
# ---------------------------------------------------------------------------

def test_duel_result_fields():
    r = DuelResult(
        model_a="llama3",
        model_b="mistral",
        prompt="test prompt",
        response_a="response from llama3",
        response_b="response from mistral",
        elapsed_a=1.2,
        elapsed_b=0.8,
    )
    assert r.model_a == "llama3"
    assert r.model_b == "mistral"
    assert r.elapsed_a == pytest.approx(1.2)
    assert isinstance(r.response_a, str)


# ---------------------------------------------------------------------------
# run_duel (mocked Ollama)
# ---------------------------------------------------------------------------

def test_run_duel_returns_duel_result():
    with patch("llm_model_duel.main.generate") as mock_gen:
        mock_gen.side_effect = ["Answer from A", "Answer from B"]
        result = run_duel("model-a", "model-b", "What is the capital of France?")

    assert isinstance(result, DuelResult)
    assert result.response_a == "Answer from A"
    assert result.response_b == "Answer from B"
    assert mock_gen.call_count == 2


def test_run_duel_passes_prompt_to_both_models():
    with patch("llm_model_duel.main.generate") as mock_gen:
        mock_gen.side_effect = ["A", "B"]
        run_duel("llama3", "mistral", "Explain gravity")

    calls = mock_gen.call_args_list
    # Both calls receive the same prompt string
    assert calls[0][0][1] == calls[1][0][1]


def test_run_duel_with_system_prompt():
    with patch("llm_model_duel.main.generate") as mock_gen:
        mock_gen.side_effect = ["A", "B"]
        result = run_duel("llama3", "mistral", "Hi", system="Be concise.")

    assert "Be concise." in result.prompt
    assert "Hi" in result.prompt


def test_run_duel_records_model_names():
    with patch("llm_model_duel.main.generate") as mock_gen:
        mock_gen.side_effect = ["A", "B"]
        result = run_duel("llama3", "mistral", "test")

    assert result.model_a == "llama3"
    assert result.model_b == "mistral"


# ---------------------------------------------------------------------------
# LLM client error handling
# ---------------------------------------------------------------------------

def test_run_duel_propagates_connection_error():
    err = ConnectionError("no server")
    with patch("llm_model_duel.main.generate", side_effect=err):
        with pytest.raises(ConnectionError):
            run_duel("a", "b", "test")
