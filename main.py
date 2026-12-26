"""Основной файл запуска программы."""

import argparse
import logging
from pathlib import Path
from src.habit_tracker import (
    HabitTracker,
    Pipeline,
    create_streak_filter,
    create_frequency_filter,
    create_category_filter,
    setup_logging,
    __version__
)
from src.habit_tracker.modes import analyze, stats


def parse_args():
    """Обработка аргументов командной строки."""

    parser = argparse.ArgumentParser(
        description="Трекер привычек"
    )

    parser.add_argument("-i", "--input", required=True)
    parser.add_argument("-o", "--output", required=True)

    parser.add_argument(
        "--mode",
        choices=["process", "analyze", "stats"],
        required=True
    )

    parser.add_argument("--min-streak", type=int)
    parser.add_argument("--min-per-week", type=int)
    parser.add_argument("--category")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument(
        "--version",
        action="version",
        version=__version__
    )
    return parser.parse_args()

def main():
    """Основная функция программы."""

    args = parse_args()

    setup_logging(args.verbose)

    try:
        tracker = HabitTracker.from_json(Path(args.input))

        filters = []

        if args.min_streak is not None:
            filters.append(
                create_streak_filter(args.min_streak)
            )

        if args.min_per_week is not None:
            filters.append(
                create_frequency_filter(args.min_per_week)
            )

        if args.category is not None:
            filters.append(
                create_category_filter(args.category)
            )

        pipeline = Pipeline(filters)

        if args.mode == "process":
            result = pipeline.run(tracker, Path(args.output))
            logging.info("Обработано привычек: %s", len(result))
            logging.info("Результат сохранён")

        elif args.mode == "analyze":
            result = tracker(pipeline)
            analyze(result)
            result.save(Path(args.output))

        elif args.mode == "stats":
            result = tracker(pipeline)
            stats(result)
            result.save(Path(args.output))

        return 0

    except FileNotFoundError as error:
        logging.error("Файл не найден: %s", error.filename)
        return 1

    except (ValueError, KeyError, TypeError) as error:
        logging.error("Ошибка в данных: %s", error)
        return 2

    except OSError as error:
        logging.error("Ошибка работы с файлом: %s", error)
        return 3


if __name__ == "__main__":
    raise SystemExit(main())

