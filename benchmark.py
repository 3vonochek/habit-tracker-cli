import timeit

from src.habit_tracker import HabitTracker

from src.habit_tracker.analyzers import (
    longest_streak,
    completion
)


tracker = HabitTracker.from_json("data/habits.json")

habit = next(iter(tracker))

time1 = timeit.timeit(
    lambda: longest_streak(habit),
    number=10000
)

time2 = timeit.timeit(
    lambda: completion(habit),
    number=10000
)

print("Количество запусков: 10000")
print("longest_streak:", time1, "сек.")
print("completion:", time2, "сек.")

print("Среднее время longest_streak:", time1 / 10000)
print("Среднее время completion:", time2 / 10000)