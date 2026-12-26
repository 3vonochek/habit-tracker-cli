from datetime import date

from src.habit_tracker.factories import (
    create_category_filter,
    create_streak_filter,
    create_frequency_filter,
    create_pipeline
)


def make_habit():
    return {
        "name": "Зарядка",
        "category": "здоровье",
        "goal_per_week": 5,
        "dates": [date.today().isoformat()]
    }


def test_category_filter():
    check = create_category_filter("здоровье")

    assert check(make_habit()) is True


def test_streak_filter():
    check = create_streak_filter(1)

    assert check(make_habit()) is True


def test_frequency_filter():
    check = create_frequency_filter(2)

    assert check(make_habit()) is False


def test_create_pipeline():
    habits = [make_habit()]

    filters = [
        create_category_filter("здоровье"),
        create_frequency_filter(1)
    ]

    pipeline = create_pipeline(filters)

    assert len(pipeline(habits)) == 1