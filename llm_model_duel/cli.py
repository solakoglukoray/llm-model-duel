"""CLI entry point — typer-based interface for llm-model-duel."""

from __future__ import annotations

from typing import Optional

import typer
from rich.columns import Columns
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.rule import Rule
from rich.text import Text

from .llm import list_models
from .main import run_duel

app = typer.Typer(
    name="llm-model-duel",
    help="Side-by-side terminal comparison of two Ollama models.",
    add_completion=False,
)
console = Console()


def _panel(title: str, content: str, elapsed: float, color: str) -> Panel:
    body = (
        Markdown(content) if content.strip() else Text("(no response)", style="dim")
    )
    subtitle = f"[dim]{elapsed:.2f}s[/dim]"
    return Panel(
        body,
        title=f"[bold {color}]{title}[/bold {color}]",
        subtitle=subtitle,
        border_style=color,
        expand=True,
    )


@app.command()
def duel(
    model_a: str = typer.Argument(..., help="First Ollama model (e.g. llama3)"),
    model_b: str = typer.Argument(..., help="Second Ollama model (e.g. mistral)"),
    prompt: str = typer.Option(
        ..., "--prompt", "-p", help="Prompt to send to both models"
    ),
    system: Optional[str] = typer.Option(
        None,
        "--system",
        "-s",
        help="Optional system prompt prepended to the user prompt",
    ),
    base_url: str = typer.Option(
        "http://localhost:11434", "--base-url", help="Ollama API base URL"
    ),
    raw: bool = typer.Option(
        False, "--raw", help="Print raw text output without Rich formatting"
    ),
) -> None:
    """Run a prompt duel between two Ollama models and display a side-by-side diff."""
    header = (
        f"[bold]LLM Model Duel[/bold]  [dim]{model_a}[/dim] vs [dim]{model_b}[/dim]"
    )
    console.print(Rule(header))
    console.print(f"[bold cyan]Prompt:[/bold cyan] {prompt}\n")

    with console.status("[bold green]Querying both models...[/bold green]"):
        try:
            result = run_duel(
                model_a, model_b, prompt, system=system, base_url=base_url
            )
        except (ConnectionError, RuntimeError) as exc:
            console.print(f"[bold red]Error:[/bold red] {exc}")
            raise typer.Exit(1)

    if raw:
        console.print(
            f"\n--- {model_a} ({result.elapsed_a:.2f}s) ---\n{result.response_a}"
        )
        console.print(
            f"\n--- {model_b} ({result.elapsed_b:.2f}s) ---\n{result.response_b}"
        )
        return

    panel_a = _panel(model_a, result.response_a, result.elapsed_a, "cyan")
    panel_b = _panel(model_b, result.response_b, result.elapsed_b, "magenta")
    console.print(Columns([panel_a, panel_b], equal=True, expand=True))


@app.command()
def models(
    base_url: str = typer.Option(
        "http://localhost:11434", "--base-url", help="Ollama API base URL"
    ),
) -> None:
    """List locally available Ollama models."""
    try:
        names = list_models(base_url=base_url)
    except ConnectionError as exc:
        console.print(f"[bold red]Error:[/bold red] {exc}")
        raise typer.Exit(1)

    if not names:
        console.print(
            "[yellow]No models found. Pull one with:[/yellow] ollama pull llama3"
        )
        return

    console.print("[bold]Available models:[/bold]")
    for name in names:
        console.print(f"  • {name}")
