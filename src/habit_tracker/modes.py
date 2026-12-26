"""Режимы работы трекера привычек."""

import logging

from .analyzers.tracker import (
    longest_streak,
    completion,
    by_categories
)


def analyze(tracker):
    """Подробный анализ привычек."""

    for habit in tracker.calculate():
        logging.info("Привычка: %s", habit["name"])
        logging.info("Категория: %s", habit["category"])
        logging.info("Текущая серия: %s", habit["current_streak"])
        logging.info("Максимальная серия: %s", habit["longest_streak"])
        logging.info("Выполнение: %s%%", habit["completion"])


def stats(tracker):
    """Вывод общей статистики."""

    if len(tracker) == 0:
        logging.warning("Привычки не найдены")
        return

    best = max(tracker, key=longest_streak)

    logging.info(
        "Самая длинная серия: %s - %s дн.",
        best["name"],
        longest_streak(best)
    )

    total = 0

    for habit in tracker:
        total += completion(habit)

    average = total / len(tracker)

    logging.info("Среднее выполнение: %.2f%%", average)

    categories = by_categories(tracker)

    for category in categories:
        logging.info(
            "%s: %s",
            category,
            ", ".join(categories[category])
        )