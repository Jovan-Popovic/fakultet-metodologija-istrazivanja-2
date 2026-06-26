"""Deepening of H2: AI agents and where human judgement is retained."""

from __future__ import annotations

import logging

import matplotlib.pyplot as plt
import pandas as pd

from mi2analysis.plotting import ACCENT, PRIMARY, save_figure, save_table

logger = logging.getLogger(__name__)

BENEFIT_LABELS: dict[str, str] = {
    "AI agents have increased my productivity.": "Povećali produktivnost",
    "AI agents have reduced the time spent on specific development tasks.": "Smanjili vrijeme na zadacima",
    "AI agents have helped me automate repetitive tasks.": "Automatizovali ponavljajuće zadatke",
    "AI agents have accelerated my learning about new technologies or codebases.": "Ubrzali učenje tehnologija",
    "AI agents have helped me solve complex problems more effectively.": "Pomogli kod složenih problema",
    "AI agents have improved the quality of my code.": "Poboljšali kvalitet koda",
}

CHALLENGE_LABELS: dict[str, str] = {
    "I am concerned about the accuracy of the information provided by AI agents.": "Zabrinutost za tačnost",
    "I have concerns about the security and privacy of data when using AI agents.": "Zabrinutost za sigurnost i privatnost",
    "The cost of using certain AI agent platforms is a barrier.": "Cijena platformi kao barijera",
    "Integrating AI agents with my existing tools and workflows can be difficult.": "Teška integracija u tokove rada",
    "It takes significant time and effort to learn how to use AI agents effectively.": "Potrebno vrijeme za savladavanje",
}

HUMAN_LABELS: dict[str, str] = {
    "When I don’t trust AI’s answers": "Kad ne vjerujem AI odgovorima",
    "When I have ethical or security concerns about code": "Kad imam etičke/sigurnosne sumnje o kodu",
    "When I want to fully understand something": "Kad želim potpuno da razumijem",
    "When I want to learn best practices": "Kad učim najbolje prakse",
    "When I’m stuck and can’t explain the problem": "Kad sam zaglavljen i ne umijem da objasnim",
    "When I need help fixing complex or unfamiliar code": "Kad rješavam složen/nepoznat kod",
    "When I want to compare different solutions": "Kad poredim različita rješenja",
    "When I need quick help troubleshooting": "Kad mi treba brza pomoć",
}

_IMPACT_COLUMNS = [
    "AIAgentImpactStrongly agree",
    "AIAgentImpactSomewhat agree",
    "AIAgentImpactNeutral",
    "AIAgentImpactSomewhat disagree",
    "AIAgentImpactStrongly disagree",
]
_CHALLENGE_COLUMNS = [
    "AIAgentChallengesStrongly agree",
    "AIAgentChallengesSomewhat agree",
    "AIAgentChallengesNeutral",
    "AIAgentChallengesSomewhat disagree",
    "AIAgentChallengesStrongly disagree",
]


def _agreement(
    frame: pd.DataFrame, statements: dict[str, str], all_columns: list[str]
) -> tuple[pd.Series, int]:
    """Percentage agreeing (strongly or somewhat) with each statement."""
    agree_columns = all_columns[:2]
    base = int(frame[all_columns].notna().any(axis=1).sum())
    values = {
        label: 100
        * sum(
            frame[column].fillna("").str.contains(statement, regex=False).sum()
            for column in agree_columns
        )
        / base
        for statement, label in statements.items()
    }
    return pd.Series(values).round(1).sort_values(), base


def agent_adoption_pct(frame: pd.DataFrame) -> float:
    """Percentage of respondents already using AI agents."""
    answered = frame["AIAgents"].dropna()
    return float(answered.str.startswith("Yes").mean() * 100)


def render(frame: pd.DataFrame) -> None:
    """Write figures for agent benefits, challenges and human retention."""
    logger.info(
        "AI agents: adoption %.1f%%, benefits, challenges, human retention",
        agent_adoption_pct(frame),
    )
    benefits, benefit_base = _agreement(frame, BENEFIT_LABELS, _IMPACT_COLUMNS)
    save_table(benefits.to_frame("slaže_se_pct"), "h3_koristi_agenata")
    fig, ax = plt.subplots(figsize=(7.6, 4))
    colors = [
        ACCENT if "kvalitet" in label.lower() else PRIMARY for label in benefits.index
    ]
    ax.barh(list(benefits.index), benefits.to_numpy(), color=colors)
    ax.set_xlabel(f"% ispitanika koji se slažu (n={benefit_base})")
    ax.set_title("Percipirane koristi AI agenata u razvoju")
    save_figure(fig, "h3_koristi_agenata")

    challenges, challenge_base = _agreement(frame, CHALLENGE_LABELS, _CHALLENGE_COLUMNS)
    save_table(challenges.to_frame("slaže_se_pct"), "h3_izazovi_agenata")
    fig, ax = plt.subplots(figsize=(7.6, 3.6))
    ax.barh(list(challenges.index), challenges.to_numpy(), color=ACCENT)
    ax.set_xlabel(f"% ispitanika koji se slažu (n={challenge_base})")
    ax.set_title("Izazovi i zabrinutosti u vezi sa AI agentima")
    save_figure(fig, "h3_izazovi_agenata")

    answers = frame["AIHuman"].dropna()
    human_base = len(answers)
    counts = answers.str.split(";").explode().value_counts() / human_base * 100
    selected = counts[[key for key in HUMAN_LABELS if key in counts.index]].round(1)
    selected = selected.rename(HUMAN_LABELS).sort_values()
    save_table(selected.to_frame("procenat"), "h3_zadrzavanje_covjeka")
    fig, ax = plt.subplots(figsize=(7.8, 4))
    ax.barh(list(selected.index), selected.to_numpy(), color=PRIMARY)
    ax.set_xlabel(f"% ispitanika (više odgovora, n={human_base})")
    ax.set_title("Situacije u kojima developeri traže ljudsku procjenu")
    save_figure(fig, "h3_zadrzavanje_covjeka")
