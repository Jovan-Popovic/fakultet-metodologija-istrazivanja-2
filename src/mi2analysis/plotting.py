"""Matplotlib styling and helpers for saving figures and tables."""

from __future__ import annotations

import logging

import matplotlib
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure

from mi2analysis.labels import translate_index
from mi2analysis.paths import FIGURES_DIR, TABLES_DIR, ensure_output_dirs

logger = logging.getLogger(__name__)

PRIMARY = "#2e6f8e"
ACCENT = "#c44e52"
MUTED = "#8a8a8a"


def setup_style() -> None:
    """Apply the shared chart style."""
    matplotlib.rcParams.update(
        {
            "figure.dpi": 150,
            "savefig.dpi": 150,
            "font.size": 10,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.grid.axis": "x",
            "grid.alpha": 0.3,
        }
    )


def save_figure(fig: Figure, name: str) -> None:
    """Save a figure as PNG into the figures directory."""
    ensure_output_dirs()
    fig.tight_layout()
    path = (FIGURES_DIR / f"{name}.png").resolve()
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
    logger.info("Saved figure: [link=file://%s]%s[/link]", path, path)


def save_table(frame: pd.DataFrame, name: str) -> None:
    """Save a table as UTF-8 CSV into the tables directory."""
    ensure_output_dirs()
    path = (TABLES_DIR / f"{name}.csv").resolve()
    frame.to_csv(path, encoding="utf-8-sig")
    logger.info("Saved table: [link=file://%s]%s[/link]", path, path)


def horizontal_bar(
    series: pd.Series,
    title: str,
    name: str,
    *,
    xlabel: str = "Broj ispitanika",
    color: str = PRIMARY,
    translate: bool = True,
) -> None:
    """Render and save a sorted horizontal bar chart from a value series."""
    ordered = series.sort_values()
    labels = translate_index(ordered.index) if translate else list(ordered.index)
    fig, ax = plt.subplots(figsize=(7.4, max(2.2, 0.42 * len(ordered))))
    ax.barh(labels, ordered.to_numpy(), color=color)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    save_figure(fig, name)
