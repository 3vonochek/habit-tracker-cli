"""Модуль настройки логирования."""

import logging
from pathlib import Path


def setup_logging(verbose=False):
    """Настройка логирования программы."""

    log_path = Path("data/app.log")
    log_path.parent.mkdir(parents=True, exist_ok=True)

    level = logging.INFO

    if verbose:
        level = logging.DEBUG

    console = logging.StreamHandler()

    file = logging.FileHandler(
        log_path,
        mode="a",
        encoding="utf-8"
    )

    logging.basicConfig(
        level=level,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[console, file],
        force=True
    )