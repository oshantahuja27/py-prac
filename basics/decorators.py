import time
from contextlib import contextmanager
from functools import wraps


def timed(func):
    @wraps(func)
    def inner(*args, **kwargs):
        begin = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {(time.perf_counter() - begin) * 1000:.2f}ms")
        return result

    return inner


def retry(times, catch=Exception):
    def wrap(func):
        @wraps(func)
        def inner(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except catch:
                    if attempt == times:
                        raise

        return inner

    return wrap


def memo(func):
    seen = {}

    @wraps(func)
    def inner(*args):
        if args not in seen:
            seen[args] = func(*args)
        return seen[args]

    inner.seen = seen
    return inner


@contextmanager
def section(name):
    print(f"-- {name}")
    try:
        yield
    finally:
        print(f"-- end {name}")


@memo
def stairs(n):
    return 1 if n <= 1 else stairs(n - 1) + stairs(n - 2)


if __name__ == "__main__":

    @timed
    def slow_sum(n):
        return sum(range(n))

    tries = []

    @retry(3, ValueError)
    def flaky():
        tries.append(1)
        if len(tries) < 3:
            raise ValueError("not yet")
        return "ok"

    with section("decorators"):
        print(slow_sum(100_000))
        print(flaky(), "after", len(tries))
        print("stairs 50", stairs(50))
