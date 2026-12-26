import pytest
from datetime import date, timedelta

from src.habit_tracker.analyzers import (
    HabitTracker,
    longest_streak,
    current_streak,
    frequency,
    completion,
    by_categories
)


def make_habit():
    today = date.today()

    return {
        "name": "Зарядка",
        "category": "здоровье",
        "goal_per_week": 5,
        "dates": [
            (today - timedelta(days=2)).isoformat(),
            (today - timedelta(days=1)).isoformat(),
            today.isoformat()
        ]
    }


def test_longest_streak():
    habit = make_habit()
    assert longest_streak(habit) == 3


def test_current_streak():
    habit = make_habit()
    assert current_streak(habit) == 3


def test_frequency():
    habit = make_habit()
    assert frequency(habit) == 3


def test_completion():
    habit = make_habit()
    assert completion(habit) == 60


def test_zero_goal():
    habit = make_habit()
    habit["goal_per_week"] = 0

    assert completion(habit) == 0


def test_empty_dates():
    habit = make_habit()
    habit["dates"] = []

    assert longest_streak(habit) == 0
    assert current_streak(habit) == 0
    assert frequency(habit) == 0


def test_categories():
    habits = [make_habit()]

    assert by_categories(habits) == {
        "здоровье": ["Зарядка"]
    }


def test_from_habits_list():
    tracker = HabitTracker.from_habits_list(
        [make_habit()]
    )

    assert len(tracker) == 1


def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        HabitTracker.from_json(
            tmp_path / "missing.json"
        )


def test_from_json(tmp_path):
    tracker = HabitTracker([make_habit()])

    path = tmp_path / "habits.json"

    tracker.save(path)

    result = HabitTracker.from_json(path)

    assert len(result) == 1