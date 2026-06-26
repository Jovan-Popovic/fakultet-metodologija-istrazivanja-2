"""Loading and preparation of the Stack Overflow Developer Survey 2025."""

from __future__ import annotations

import logging
import shutil

import pandas as pd

from mi2analysis.exceptions import DatasetNotFoundError
from mi2analysis.labels import (
    COMPLEXITY_SCALE,
    EXPERIENCE_BINS,
    EXPERIENCE_LABELS,
    ROLE_NAMES,
    TRUST_SCALE,
)
from mi2analysis.paths import DATA_DIR, SURVEY_CSV

KAGGLE_DATASET = "edoardogalli/stack-overflow-annual-developer-survey-2025"
_MAX_PLAUSIBLE_EXPERIENCE = 50

logger = logging.getLogger(__name__)


def download_dataset() -> None:
    """Download the raw survey dataset from Kaggle into the data directory."""
    import kagglehub

    logger.info("Downloading dataset %s from Kaggle...", KAGGLE_DATASET)
    source = kagglehub.dataset_download(KAGGLE_DATASET)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for name in ("survey_results_public.csv", "survey_results_schema.csv"):
        shutil.copy(f"{source}/{name}", DATA_DIR / name)
        logger.info("Saved %s", DATA_DIR / name)


def load_survey() -> pd.DataFrame:
    """Load the raw survey and attach derived analysis columns.

    Adds:
        trust: AIAcc mapped to a 1-5 ordinal scale.
        complexity: AIComplex mapped to a 1-5 ordinal scale.
        role: DevType mapped to the short role names used in H1.
        experience_group: WorkExp binned into experience bands.
    """
    if not SURVEY_CSV.exists():
        raise DatasetNotFoundError(str(SURVEY_CSV))
    logger.info("Loading survey from %s", SURVEY_CSV)
    frame = pd.read_csv(SURVEY_CSV, low_memory=False)
    logger.info("Loaded %d respondents, %d columns", len(frame), frame.shape[1])
    return add_derived_columns(frame)


def add_derived_columns(frame: pd.DataFrame) -> pd.DataFrame:
    """Attach the derived columns used by the analyses (pure, testable)."""
    frame = frame.copy()
    frame["trust"] = frame["AIAcc"].map(TRUST_SCALE)
    frame["complexity"] = frame["AIComplex"].map(COMPLEXITY_SCALE)
    frame["role"] = frame["DevType"].map(ROLE_NAMES)
    capped = frame["WorkExp"].where(frame["WorkExp"] <= _MAX_PLAUSIBLE_EXPERIENCE)
    frame["experience_group"] = pd.cut(
        capped, EXPERIENCE_BINS, labels=EXPERIENCE_LABELS
    )
    return frame
