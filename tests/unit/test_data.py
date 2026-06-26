from __future__ import annotations

import pandas as pd

from mi2analysis.data import add_derived_columns


def test_derived_columns_present(synthetic_survey: pd.DataFrame) -> None:
    for column in ("trust", "complexity", "role", "experience_group"):
        assert column in synthetic_survey.columns


def test_trust_scale_is_one_to_five(synthetic_survey: pd.DataFrame) -> None:
    assert synthetic_survey["trust"].dropna().between(1, 5).all()


def test_experience_group_bins() -> None:
    frame = pd.DataFrame(
        {
            "AIAcc": ["Somewhat trust"] * 3,
            "AIComplex": ["Bad at handling complex tasks"] * 3,
            "DevType": ["Developer, full-stack"] * 3,
            "WorkExp": [1, 8, 25],
        }
    )
    out = add_derived_columns(frame)
    assert list(out["experience_group"]) == ["do 2", "6-10", "preko 20"]
