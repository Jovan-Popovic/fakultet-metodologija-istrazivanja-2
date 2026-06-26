"""Domain exceptions for the analysis package."""

from __future__ import annotations


class AnalysisError(Exception):
    pass


class DatasetNotFoundError(AnalysisError):
    def __init__(self, path: str) -> None:
        super().__init__(
            f"Survey dataset not found at {path}. Run `poetry run mi2 download` first."
        )
        self.path = path
