"""Модуль фабрик фильтров."""

from ..analyzers.tracker import current_streak, frequency


def create_streak_filter(min_streak):
    """Создание фильтра по текущей серии."""

    def check(habit):
        return current_streak(habit) >= min_streak

    return check

def create_frequency_filter(min_per_week):
    """Создание фильтра по частоте выполнения."""

    def check(habit):
        return frequency(habit) >= min_per_week

    return check

def create_category_filter(category):
    """Создание фильтра по категории."""

    def check(habit):
        return habit["category"] == category

    return check

def create_pipeline(filters):
    """Создание конвейера фильтрации."""

    def pipeline(habits):
        result = habits.copy()

        for check in filters:
            result = list(filter(check, result))

        return result

    return pipeline