from time import perf_counter
from functools import wraps

def test_time(func):

    wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        result = func(*args, **kwargs)
        end = perf_counter()

        print(f"this function is active in this time: {end - start:2f}")

        return result

    return wrapper

