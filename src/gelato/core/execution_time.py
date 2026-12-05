from time import perf_counter_ns


def elapsed_time(start: int) -> int:
    return perf_counter_ns() - start
