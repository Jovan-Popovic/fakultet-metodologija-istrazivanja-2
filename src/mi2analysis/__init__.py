"""Secondary analysis of the Stack Overflow Developer Survey 2025.

Generative AI and software architecture: who keeps a critical stance toward
AI output and which tasks stay outside the reach of AI integration.
"""

from __future__ import annotations

from mi2analysis.data import add_derived_columns, download_dataset, load_survey
from mi2analysis.exceptions import AnalysisError, DatasetNotFoundError
from mi2analysis.logging_setup import configure_logging
from mi2analysis.roles import RoleStats

__version__ = "0.1.0"

__all__ = [
    "AnalysisError",
    "DatasetNotFoundError",
    "RoleStats",
    "add_derived_columns",
    "configure_logging",
    "download_dataset",
    "load_survey",
]
