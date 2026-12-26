"""Модуль декораторов."""

import logging
import time
from functools import wraps


def log_calls(func):
    """Логирование вызовов функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info("Вызов функции %s", func.__name__)

        result = func(*args, **kwargs)

        logging.info("Функция %s завершена", func.__name__)

        return result

    return wrapper

def count_calls(func):
    """Подсчёт количества вызовов функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.count += 1

        logging.debug(
            "Функция %s вызвана %s раз",
            func.__name__,
            wrapper.count
        )

        return func(*args, **kwargs)

    wrapper.count = 0

    return wrapper

def measure_time(func):
    """Измерение времени выполнения функции."""

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        result = func(*args, **kwargs)

        end = time.perf_counter()

        logging.info(
            "Время выполнения %s: %.6f сек.",
            func.__name__,
            end - start
        )

        return result

    return wrapper