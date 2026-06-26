from __future__ import annotations

from mi2analysis.labels import CATEGORY_LABELS, translate, translate_index


def test_translate_known_value() -> None:
    assert translate("Yes, I use AI tools daily") == "Da, koristim svakodnevno"


def test_translate_unknown_value_passthrough() -> None:
    assert translate("Some unmapped value") == "Some unmapped value"


def test_translate_index_matches_length() -> None:
    keys = list(CATEGORY_LABELS)[:5]
    assert len(translate_index(keys)) == len(keys)
