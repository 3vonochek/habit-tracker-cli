import cProfile
import pstats

from src.habit_tracker import HabitTracker, Pipeline


tracker = HabitTracker.from_json("data/habits.json")
pipeline = Pipeline([])

profiler = cProfile.Profile()

profiler.enable()

pipeline.run(tracker, "data/output.json")

profiler.disable()

stats = pstats.Stats(profiler)
stats.sort_stats("cumulative")
stats.print_stats(5)