from itertools import islice


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def chunks(items, size):
    for i in range(0, len(items), size):
        yield items[i : i + size]


def flatten(items):
    for item in items:
        if isinstance(item, (list, tuple)):
            yield from flatten(item)
        else:
            yield item


def running_mean():
    total, count, mean = 0, 0, None
    while True:
        value = yield mean
        total += value
        count += 1
        mean = total / count


if __name__ == "__main__":
    print("fib", list(islice(fib(), 10)))
    print("chunks", list(chunks([1, 2, 3, 4, 5], 2)))
    print("flat", list(flatten([1, [2, [3, 4]], (5,)])))
    mean = running_mean()
    next(mean)
    print("means", [mean.send(n) for n in (10, 20, 60)])
