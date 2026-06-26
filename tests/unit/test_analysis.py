from __future__ import annotations

import pandas as pd

from mi2analysis import agents, comparison, roles, tasks


def test_roles_compute_returns_stats(synthetic_survey: pd.DataFrame) -> None:
    result = roles.compute(synthetic_survey)
    assert not result.by_role.empty
    assert -1.0 <= result.spearman_trust_rho <= 1.0
    assert 0.0 <= result.kruskal_p <= 1.0


def test_tasks_compute_is_sorted_and_complete(synthetic_survey: pd.DataFrame) -> None:
    table = tasks.compute(synthetic_survey)
    assert len(table) == len(tasks.TASK_LABELS)
    uses = table["koristi_AI_pct"].tolist()
    assert uses == sorted(uses, reverse=True)


def test_comparison_table_shape(synthetic_survey: pd.DataFrame) -> None:
    table = comparison.compute(synthetic_survey)
    assert table.shape == (3, 2)
    assert (table["SO 2025 (n≈30–34 hilj.)"].between(0, 100)).all()


def test_agent_adoption_is_percentage(synthetic_survey: pd.DataFrame) -> None:
    assert 0.0 <= agents.agent_adoption_pct(synthetic_survey) <= 100.0
