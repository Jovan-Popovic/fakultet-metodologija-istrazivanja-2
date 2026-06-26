"""H2: AI integration by architectural/system complexity of the task."""

from __future__ import annotations

import logging

import matplotlib.pyplot as plt
import pandas as pd

from mi2analysis.plotting import ACCENT, MUTED, PRIMARY, save_figure, save_table

logger = logging.getLogger(__name__)

# Task label -> Montenegrin display name, ordered from least to most system-level.
TASK_LABELS: dict[str, str] = {
    "Search for answers": "Pretraga odgovora",
    "Writing code": "Pisanje koda",
    "Learning new concepts or technologies": "Učenje novih tehnologija",
    "Debugging or fixing code": "Debugging",
    "Generating content or synthetic data": "Generisanje sadržaja/podataka",
    "Documenting code": "Dokumentovanje koda",
    "Learning about a codebase": "Upoznavanje codebase-a",
    "Creating or maintaining documentation": "Održavanje dokumentacije",
    "Testing code": "Testiranje koda",
    "Committing and reviewing code": "Commit i code review",
    "Project planning": "Planiranje projekta",
    "Predictive analytics": "Prediktivna analitika",
    "Deployment and monitoring": "Deployment i monitoring",
}

_COLUMN_GROUPS: dict[str, list[str]] = {
    "uses": ["AIToolCurrently partially AI", "AIToolCurrently mostly AI"],
    "plans": ["AIToolPlan to partially use AI", "AIToolPlan to mostly use AI"],
    "declines": ["AIToolDon't plan to use AI for this task"],
}


def compute(frame: pd.DataFrame) -> pd.DataFrame:
    """Return per-task adoption percentages, sorted by current AI use."""
    rows: dict[str, dict[str, float]] = {}
    for task, label in TASK_LABELS.items():
        counts = {
            group: sum(
                frame[column].fillna("").str.contains(task, regex=False).sum()
                for column in columns
            )
            for group, columns in _COLUMN_GROUPS.items()
        }
        total = sum(counts.values())
        scale = 100 / total if total else 0.0
        rows[label] = {
            "koristi_AI_pct": scale * counts["uses"],
            "planira_pct": scale * counts["plans"],
            "ne_planira_pct": scale * counts["declines"],
            "n": total,
        }
    return pd.DataFrame(rows).T.sort_values("koristi_AI_pct", ascending=False).round(1)


def render(frame: pd.DataFrame) -> pd.DataFrame:
    """Compute H2 table and write the stacked and resistance figures."""
    logger.info("H2: AI integration by task complexity")
    table = compute(frame)
    top = table.index[0]
    bottom = table.index[-1]
    logger.info(
        "H2: highest integration %s (%.1f%%), lowest %s (%.1f%%)",
        top,
        table.loc[top, "koristi_AI_pct"],
        bottom,
        table.loc[bottom, "koristi_AI_pct"],
    )
    save_table(table, "h2_integracija_po_zadatku")

    stacked = table.sort_values("koristi_AI_pct")
    fig, ax = plt.subplots(figsize=(8, 5.5))
    left = stacked["koristi_AI_pct"] * 0
    segments = [
        ("koristi_AI_pct", "Već koristi AI", PRIMARY),
        ("planira_pct", "Planira AI (3–5 god.)", MUTED),
        ("ne_planira_pct", "Ne planira AI", ACCENT),
    ]
    for column, label, color in segments:
        ax.barh(stacked.index, stacked[column], left=left, color=color, label=label)
        left = left + stacked[column]
    ax.set_xlim(0, 100)
    ax.set_xlabel("% odgovora za dati zadatak")
    ax.set_title("Integracija AI u razvojni proces po vrsti zadatka")
    ax.legend(loc="lower right", framealpha=0.9)
    ax.grid(visible=False)
    save_figure(fig, "h2_integracija_po_zadatku")

    resistance = table.sort_values("ne_planira_pct")
    fig, ax = plt.subplots(figsize=(7.5, 5))
    ax.barh(resistance.index, resistance["ne_planira_pct"], color=ACCENT)
    ax.set_xlabel('% odgovora "ne planiram AI za ovaj zadatak"')
    ax.set_title("Otpor prema AI integraciji po vrsti zadatka")
    save_figure(fig, "h2_otpor_po_zadatku")
    return table
