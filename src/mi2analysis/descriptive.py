"""Descriptive analysis of the global sample (figures 1-8 in the paper)."""

from __future__ import annotations

import logging

import matplotlib.pyplot as plt
import pandas as pd

from mi2analysis.plotting import PRIMARY, horizontal_bar, save_figure, save_table

logger = logging.getLogger(__name__)


def _percentage(series: pd.Series) -> pd.Series:
    counts = series.value_counts()
    return (counts / counts.sum() * 100).round(1)


def render(frame: pd.DataFrame) -> None:
    """Produce all descriptive figures and tables."""
    logger.info("Descriptive analysis: building sample profile and usage figures")
    roles = frame["DevType"].value_counts().head(12)
    horizontal_bar(roles, "Struktura uzorka prema ulozi (12 najčešćih)", "01_uloge")
    save_table(roles.to_frame("broj"), "01_uloge")

    experience = (
        frame["experience_group"]
        .value_counts()
        .reindex(["do 2", "3-5", "6-10", "11-20", "preko 20"])
    )
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    experience.plot.bar(ax=ax, color=PRIMARY, rot=0)
    ax.set_title("Radno iskustvo ispitanika (godine)")
    ax.set_ylabel("Broj ispitanika")
    ax.set_xlabel("Godine radnog iskustva")
    ax.grid(axis="y", alpha=0.3)
    ax.grid(axis="x", visible=False)
    save_figure(fig, "02_iskustvo")
    save_table(experience.to_frame("broj"), "02_iskustvo")

    horizontal_bar(
        frame["OrgSize"].value_counts(), "Veličina organizacije", "03_organizacija"
    )

    usage = _percentage(frame["AISelect"])
    horizontal_bar(
        usage,
        "Korišćenje AI alata u razvoju",
        "04_koriscenje_ai",
        xlabel="% ispitanika koji su odgovorili",
    )
    save_table(usage.to_frame("procenat"), "04_koriscenje_ai")

    likert = [
        ("AISent", "Stav prema AI alatima u razvoju", "05_sentiment"),
        ("AIAcc", "Povjerenje u tačnost AI izlaza", "06_povjerenje"),
        ("AIComplex", "Ocjena sposobnosti AI za kompleksne zadatke", "07_kompleksnost"),
    ]
    for column, title, name in likert:
        share = _percentage(frame[column])
        horizontal_bar(share, title, name, xlabel="% ispitanika koji su odgovorili")
        save_table(share.to_frame("procenat"), name)

    answered = frame["AIFrustration"].notna().sum()
    frustrations = (
        frame["AIFrustration"].dropna().str.split(";").explode().value_counts()
        / answered
        * 100
    ).round(1)
    horizontal_bar(
        frustrations.head(7),
        "Najčešći problemi pri korišćenju AI alata",
        "08_frustracije",
        xlabel="% ispitanika (više odgovora)",
    )
    save_table(frustrations.to_frame("procenat"), "08_frustracije")
    logger.info("Descriptive analysis: 8 figures written")
