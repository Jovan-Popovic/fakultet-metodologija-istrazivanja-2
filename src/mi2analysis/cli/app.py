from __future__ import annotations

import logging

import pandas as pd
import typer
from rich.console import Console
from rich.table import Table

from mi2analysis import agents, comparison, descriptive, roles, tasks
from mi2analysis.data import download_dataset, load_survey
from mi2analysis.exceptions import AnalysisError
from mi2analysis.logging_setup import configure_logging

app = typer.Typer(
    add_completion=False,
    help="Analysis of the Stack Overflow Developer Survey 2025: "
    "generative AI and software architecture.",
)
console = Console()


@app.callback()
def _main(
    verbose: bool = typer.Option(
        False, "--verbose", "-v", help="Enable debug-level logging."
    ),
) -> None:
    configure_logging(level=logging.DEBUG if verbose else logging.INFO)


@app.command()
def download() -> None:
    """Download the raw survey dataset (~140 MB) into the data directory."""
    with console.status("Downloading dataset from Kaggle..."):
        download_dataset()
    console.print("[green]Dataset downloaded.[/green]")


@app.command()
def descriptive_stats() -> None:
    """Render the descriptive figures of the global sample (figures 1-8)."""
    frame = _load()
    descriptive.render(frame)
    console.print(f"Descriptive figures written for {len(frame)} respondents.")


@app.command(name="h1")
def hypothesis_roles() -> None:
    """H1: trust in AI output by role and experience."""
    result = roles.render(_load())
    table = Table(title="H1 - trust by role")
    table.add_column("Role", style="cyan")
    table.add_column("n", justify="right")
    table.add_column("Mean trust (1-5)", justify="right")
    for role, row in result.by_role.iterrows():
        table.add_row(str(role), str(int(row["n"])), f"{row['trust']:.2f}")
    console.print(table)
    console.print(
        f"Kruskal-Wallis H={result.kruskal_h:.1f}, p={result.kruskal_p:.2g} | "
        f"Spearman experience x trust rho={result.spearman_trust_rho:.3f} "
        f"(p={result.spearman_trust_p:.2g}, n={result.experience_n})"
    )


@app.command(name="h2")
def hypothesis_tasks() -> None:
    """H2: AI integration by task complexity."""
    table = tasks.render(_load())
    console.print(table.to_string())


@app.command()
def agentic() -> None:
    """Deepening analysis: AI agents and where human judgement is retained."""
    frame = _load()
    agents.render(frame)
    console.print(
        f"AI agents already used by {agents.agent_adoption_pct(frame):.1f}% of respondents."
    )


@app.command()
def compare() -> None:
    """Compare the global sample with the primary MI1 survey (n=26)."""
    table = comparison.render(_load())
    console.print(table.to_string())


@app.command(name="all")
def run_all() -> None:
    """Run every analysis and regenerate all figures and tables."""
    frame = _load()
    descriptive.render(frame)
    roles.render(frame)
    tasks.render(frame)
    agents.render(frame)
    comparison.render(frame)
    console.print("[green]All figures and tables regenerated under results/.[/green]")


def _load() -> pd.DataFrame:
    try:
        return load_survey()
    except AnalysisError as exc:
        raise typer.BadParameter(str(exc)) from exc


if __name__ == "__main__":
    app()
