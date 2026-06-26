"""Comparison of the global sample with the primary MI1 survey (n=26)."""

from __future__ import annotations

import logging

import matplotlib.pyplot as plt
import pandas as pd

from mi2analysis.plotting import ACCENT, PRIMARY, save_figure, save_table

logger = logging.getLogger(__name__)

# Indicators from the prior MI1 survey (n=26), used as a fixed reference.
MI1_INDICATORS: dict[str, float] = {
    "daily_use": 73.1,
    "needs_rework": 61.5,
    "weak_for_complex": 84.6,
}

_ROW_LABELS = [
    "Koristi AI svakodnevno",
    'AI kod traži naknadne ispravke /\n"almost right, but not quite"',
    "AI slabiji za kompleksne zadatke /\nloše rješava kompleksne",
]


def compute(frame: pd.DataFrame) -> pd.DataFrame:
    """Build the MI1-vs-global comparison table on three shared indicators."""
    usage = frame["AISelect"].dropna()
    daily = (usage == "Yes, I use AI tools daily").mean() * 100

    frustration = frame["AIFrustration"].dropna()
    almost_right = (
        frustration.str.contains(
            "AI solutions that are almost right, but not quite", regex=False
        ).mean()
        * 100
    )

    complexity = frame["complexity"].dropna()
    poor_for_complex = (complexity <= 2).mean() * 100

    return pd.DataFrame(
        {
            "MI1 anketa (n=26)": [
                MI1_INDICATORS["daily_use"],
                MI1_INDICATORS["needs_rework"],
                MI1_INDICATORS["weak_for_complex"],
            ],
            "SO 2025 (n≈30–34 hilj.)": [daily, almost_right, poor_for_complex],
        },
        index=_ROW_LABELS,
    ).round(1)


def render(frame: pd.DataFrame) -> pd.DataFrame:
    """Compute and plot the MI1-vs-global comparison."""
    logger.info("Comparison: MI1 survey (n=26) vs global sample")
    table = compute(frame)
    save_table(table, "mi1_poredjenje")

    fig, ax = plt.subplots(figsize=(7.5, 4))
    table.plot.barh(ax=ax, color=[ACCENT, PRIMARY])
    ax.set_xlim(0, 100)
    ax.set_xlabel("% ispitanika")
    ax.set_title("Lokalni uzorak (MI1) naspram globalnog uzorka (SO 2025)")
    ax.invert_yaxis()
    ax.legend(loc="lower right", framealpha=0.9)
    save_figure(fig, "mi1_poredjenje")
    return table
