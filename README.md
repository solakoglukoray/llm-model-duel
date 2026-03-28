# llm-model-duel

[![CI](https://github.com/solakoglukoray/llm-model-duel/actions/workflows/ci.yml/badge.svg)](https://github.com/solakoglukoray/llm-model-duel/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> Answer the LocalLLaMA question that comes up every day: **which model wins for my task?** Send the same prompt to two local Ollama models and see their responses side-by-side in your terminal — with timing.

```
─────────────────────── LLM Model Duel  llama3 vs mistral ───────────────────────

╭──────────────── llama3 ─────────────────╮ ╭──────────────── mistral ────────────────╮
│ A process is an independent program in  │ │ A process is an isolated execution      │
│ execution with its own memory space...  │ │ environment managed by the OS...        │
╰────────────────── 3.41s ───────────────╯ ╰────────────────── 2.87s ───────────────╯
```

## Features

- Side-by-side Rich terminal panels — responses render as Markdown
- Per-model latency shown in each panel footer
- Optional system prompt (`--system`) applied to both models identically
- `--raw` flag for plain-text output (pipe-friendly)
- `models` subcommand to list locally available Ollama models
- Zero API keys — works entirely with local Ollama

## Requirements

[Ollama](https://ollama.com) must be installed and running:

```bash
ollama serve          # start the server
ollama pull llama3    # pull your first model
ollama pull mistral   # pull a second model to compare
```

## Installation

```bash
pip install llm-model-duel
```

Or run from source:

```bash
git clone https://github.com/solakoglukoray/llm-model-duel
cd llm-model-duel
pip install -e .
```

Or with Docker:

```bash
docker build -t llm-model-duel .
docker run --rm --network host llm-model-duel llama3 mistral --prompt "What is entropy?"
```

## Usage

```bash
# Basic duel
llm-model-duel llama3 mistral --prompt "Explain recursion in one paragraph."

# With a system prompt
llm-model-duel llama3 phi3 \
  --prompt "Reverse a linked list." \
  --system "You are a senior software engineer. Be concise and use Python."

# Raw text output (great for piping or logging)
llm-model-duel llama3 mistral --prompt "What is 42?" --raw

# List available models
llm-model-duel models
```

## Development

```bash
git clone https://github.com/solakoglukoray/llm-model-duel
cd llm-model-duel
pip install -e ".[dev]"
pytest
ruff check .
```

## How it works

1. Both models are queried sequentially against the same prompt string
2. Responses are rendered as Markdown inside Rich `Panel` widgets
3. `Columns` lays them out side-by-side at equal width
4. Elapsed time per model is shown in each panel subtitle

## Contributing

PRs welcome. Run `ruff check .` and `pytest` before submitting.

## License

MIT
