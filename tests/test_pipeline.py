from src.habit_tracker import (
    HabitTracker,
    Pipeline,
    create_category_filter
)


def test_pipeline():
    habits = [
        {
            "name": "Зарядка",
            "category": "здоровье",
            "goal_per_week": 5,
            "dates": []
        },
        {
            "name": "Чтение",
            "category": "учёба",
            "goal_per_week": 7,
            "dates": []
        }
    ]

    tracker = HabitTracker(habits)

    pipeline = Pipeline([
        create_category_filter("здоровье")
    ])

    result = tracker(pipeline)

    assert len(result) == 1


def test_empty_tracker():
    tracker = HabitTracker([])

    pipeline = Pipeline([])

    result = tracker(pipeline)

    assert len(result) == 0
    assert result.calculate() == []