"""Модуль конвейера обработки привычек."""

from ..factories.filters import create_pipeline
from ..decorators.tools import measure_time


class Pipeline:
    """Класс конвейера обработки."""

    def __init__(self, filters):
        self._filters = filters.copy()

    def __call__(self, habits):
        pipeline = create_pipeline(self._filters)
        return pipeline(habits)

    def add_filter(self, check):
        """Добавление нового фильтра."""
        self._filters.append(check)

    @measure_time
    def run(self, tracker, path):
        """Обработка и сохранение привычек."""
        result = tracker(self)
        result.save(path)

        return result