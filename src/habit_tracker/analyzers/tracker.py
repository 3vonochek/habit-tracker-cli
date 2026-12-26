"""Модуль для анализа привычек."""

import json
from pathlib import Path
from datetime import date, timedelta

from ..decorators.tools import log_calls, count_calls


def get_dates(habit):
    """Получение отсортированных дат привычки."""
    dates = []

    for d in habit["dates"]:
        dates.append(date.fromisoformat(d))

    return sorted(set(dates))

@count_calls
def longest_streak(habit, dates=None):
    """Расчёт самой длинной серии."""

    if dates is None:
        dates = get_dates(habit)

        if len(dates) == 0:
            return 0

        streak = 1
        maximum = 1

        for i in range(1, len(dates)):
            if (dates[i] - dates[i - 1]).days == 1:
                streak += 1
            else:
                streak = 1

            if streak > maximum:
                maximum = streak

        return maximum

def current_streak(habit, dates=None):
    """Расчёт текущей серии."""

    if dates is None:
            dates = get_dates(habit)

    if len(dates) == 0:
        return 0

    today = date.today()
    yesterday = today - timedelta(days=1)

    if dates[-1] != today and dates[-1] != yesterday:
        return 0

    streak = 1

    for i in range(len(dates) - 1, 0, -1):
        if (dates[i] - dates[i - 1]).days == 1:
            streak += 1
        else:
            break

    return streak

def frequency(habit, dates=None):
    """Количество выполнений за последние 7 дней."""

    if dates is None:
        dates = get_dates(habit)

    today = date.today()
    start = today - timedelta(days=6)

    count = 0

    for d in dates:
        if start <= d <= today:
            count += 1

    return count


def completion(habit, dates=None):
    """Расчёт процента выполнения привычки."""

    goal = habit["goal_per_week"]

    if goal <= 0:
        return 0

    count = frequency(habit, dates)
    percent = count / goal * 100

    return round(min(percent, 100), 2)


def by_categories(habits):
    """Группировка привычек по категориям."""
    categories = {}

    for habit in habits:
        category = habit["category"]

        if category not in categories:
            categories[category] = []

        categories[category].append(habit["name"])

    return categories


class HabitTracker:
    """Класс для работы с привычками."""

    def __init__(self, habits):
        self._habits = habits.copy()

    def __len__(self):
        return len(self._habits)

    def __str__(self):
        return f"Количество привычек: {len(self)}"

    def __iter__(self):
        return iter(self._habits)

    def __call__(self, pipeline):
        return HabitTracker(pipeline(self._habits))

    @classmethod
    @log_calls
    def from_json(cls, path):
        """Создание объекта из JSON-файла."""
        path = Path(path)

        with path.open("r", encoding="utf-8") as file:
            habits = json.load(file)

        return cls(habits)

    @classmethod
    def from_habits_list(cls, habits):
        """Создание объекта из списка привычек."""
        return cls(habits)

    def calculate(self):
        """Расчёт статистики всех привычек."""
        result = []

        for habit in self._habits:
            item = habit.copy()

            dates = get_dates(habit)

            item["current_streak"] = current_streak(habit, dates)
            item["longest_streak"] = longest_streak(habit, dates)
            item["completion"] = completion(habit, dates)

            result.append(item)

        return result

    @log_calls
    def save(self, path):
        """Сохранение результата в JSON-файл."""
        path = Path(path)

        with path.open("w", encoding="utf-8") as file:
            json.dump(
                self.calculate(),
                file,
                ensure_ascii=False,
                indent=4
            )