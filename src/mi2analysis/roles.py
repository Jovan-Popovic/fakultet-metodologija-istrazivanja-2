"""H1: trust in AI output by role and experience."""

from __future__ import annotations

import logging
from dataclasses import dataclass

import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

from mi2analysis.plotting import (
    ACCENT,
    PRIMARY,
    horizontal_bar,
    save_figure,
    save_table,
)

_NEUTRAL = 3.0

logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class RoleStats:
    """Aggregated H1 results used for both reporting and tests."""

    by_role: pd.DataFrame
    by_experience: pd.DataFrame
    kruskal_h: float
    kruskal_p: float
    spearman_trust_rho: float
    spearman_trust_p: float
    spearman_complexity_rho: float
    spearman_complexity_p: float
    experience_n: int


def compute(frame: pd.DataFrame) -> RoleStats:
    """Compute the H1 statistics (pure function, no file output)."""
    roled = frame.dropna(subset=["role"])
    by_role = (
        roled.groupby("role")
        .agg(
            n=("trust", "count"),
            trust=("trust", "mean"),
            complexity=("complexity", "mean"),
            distrust_pct=("trust", lambda s: (s <= 2).mean() * 100),
        )
        .round(2)
        .sort_values("trust")
    )

    groups = [series.dropna() for _, series in roled.groupby("role")["trust"]]
    kruskal_h, kruskal_p = stats.kruskal(*groups)

    by_experience = (
        frame.dropna(subset=["experience_group", "trust"])
        .groupby("experience_group", observed=True)
        .agg(
            n=("trust", "count"),
            trust=("trust", "mean"),
            complexity=("complexity", "mean"),
        )
        .round(2)
    )

    work = frame[["WorkExp", "trust", "complexity"]].dropna()
    work = work[work["WorkExp"] <= 50]
    rho_trust, p_trust = stats.spearmanr(work["WorkExp"], work["trust"])
    rho_complex, p_complex = stats.spearmanr(work["WorkExp"], work["complexity"])

    return RoleStats(
        by_role=by_role,
        by_experience=by_experience,
        kruskal_h=float(kruskal_h),
        kruskal_p=float(kruskal_p),
        spearman_trust_rho=float(rho_trust),
        spearman_trust_p=float(p_trust),
        spearman_complexity_rho=float(rho_complex),
        spearman_complexity_p=float(p_complex),
        experience_n=len(work),
    )


def render(frame: pd.DataFrame) -> RoleStats:
    """Compute H1 stats and write figures and tables."""
    logger.info("H1: trust in AI output by role and experience")
    result = compute(frame)
    logger.info(
        "H1: Kruskal-Wallis H=%.1f, p=%.2g; Spearman experience x trust rho=%.3f (n=%d)",
        result.kruskal_h,
        result.kruskal_p,
        result.spearman_trust_rho,
        result.experience_n,
    )
    save_table(result.by_role, "h1_po_ulozi")
    save_table(result.by_experience, "h1_po_iskustvu")

    fig, ax = plt.subplots(figsize=(7, 3.6))
    result.by_role["trust"].plot.barh(ax=ax, color=PRIMARY)
    ax.axvline(
        _NEUTRAL, color=ACCENT, linestyle="--", linewidth=1, label="neutralno (3)"
    )
    ax.set_xlim(1, 5)
    ax.set_title("Prosječno povjerenje u tačnost AI izlaza po ulozi (1–5)")
    ax.set_xlabel("Prosječna ocjena povjerenja")
    ax.set_ylabel("")
    ax.legend()
    save_figure(fig, "h1_povjerenje_po_ulozi")

    horizontal_bar(
        result.by_role["distrust_pct"],
        "Udio ispitanika koji ne vjeruju AI izlazu, po ulozi",
        "h1_nepovjerenje_po_ulozi",
        xlabel="% ispitanika (ocjena 1 ili 2)",
        color=ACCENT,
        translate=False,
    )

    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    result.by_experience["trust"].plot.bar(ax=ax, color=PRIMARY, rot=0)
    ax.axhline(
        _NEUTRAL, color=ACCENT, linestyle="--", linewidth=1, label="neutralno (3)"
    )
    ax.set_ylim(1, 5)
    ax.set_title("Povjerenje u AI izlaz prema godinama radnog iskustva")
    ax.set_xlabel("Godine iskustva")
    ax.set_ylabel("Prosječna ocjena (1–5)")
    ax.grid(axis="y", alpha=0.3)
    ax.grid(axis="x", visible=False)
    ax.legend()
    save_figure(fig, "h1_povjerenje_po_iskustvu")

    correlations = pd.DataFrame(
        {
            "veza": ["iskustvo x povjerenje", "iskustvo x ocjena kompleksnih zadataka"],
            "spearman_rho": [
                round(result.spearman_trust_rho, 3),
                round(result.spearman_complexity_rho, 3),
            ],
            "p": [
                f"{result.spearman_trust_p:.2g}",
                f"{result.spearman_complexity_p:.2g}",
            ],
            "n": [result.experience_n, result.experience_n],
        }
    ).set_index("veza")
    save_table(correlations, "h1_korelacije")
    return result
