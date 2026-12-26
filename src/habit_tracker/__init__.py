"""Трекер привычек."""

from .analyzers import HabitTracker

from .factories import (
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
    create_pipeline
)

from .decorators import (
    log_calls,
    count_calls,
    measure_time
)

from .pipeline import Pipeline

from .logger import setup_logging

__version__ = "1.0.0"

__all__ = [
    "HabitTracker",
    "create_streak_filter",
    "create_frequency_filter",
    "create_category_filter",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "measure_time",
    "Pipeline",
    "setup_logging",
    "__version__"
]