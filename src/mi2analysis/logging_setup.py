"""Rich-based logging configuration for the analysis package."""

from __future__ import annotations

import logging
from logging import Logger

from rich.logging import RichHandler


def configure_logging(level: int = logging.INFO) -> Logger:
    """Configure root logging with a Rich handler and return the package logger."""
    handler = RichHandler(rich_tracebacks=True, markup=True, show_path=False)
    handler.setFormatter(logging.Formatter("%(message)s"))

    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level)

    # Keep third-party debug chatter (matplotlib font matching, etc.) out of
    # our verbose output.
    for noisy in ("matplotlib", "PIL"):
        logging.getLogger(noisy).setLevel(logging.WARNING)

    package_logger = logging.getLogger("mi2analysis")
    package_logger.setLevel(level)
    return package_logger
