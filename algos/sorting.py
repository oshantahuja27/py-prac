import random


def bubble(values):
    values = list(values)
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True
        if not swapped:
            break
    return values


def selection(values):
    values = list(values)
    for i in range(len(values)):
        low = min(range(i, len(values)), key=values.__getitem__)
        values[i], values[low] = values[low], values[i]
    return values


def insertion(values):
    values = list(values)
    for i in range(1, len(values)):
        value, j = values[i], i
        while j and values[j - 1] > value:
            values[j] = values[j - 1]
            j -= 1
        values[j] = value
    return values


def merge(values):
    if len(values) < 2:
        return list(values)
    mid = len(values) // 2
    left, right = merge(values[:mid]), merge(values[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    return out + left[i:] + right[j:]


def quick(values):
    if len(values) < 2:
        return list(values)
    pivot = random.choice(values)
    return (
        quick([v for v in values if v < pivot])
        + [v for v in values if v == pivot]
        + quick([v for v in values if v > pivot])
    )


def counting(values):
    if not values:
        return []
    low = min(values)
    counts = [0] * (max(values) - low + 1)
    for value in values:
        counts[value - low] += 1
    return [i + low for i, n in enumerate(counts) for _ in range(n)]


ALL = [bubble, selection, insertion, merge, quick, counting]

if __name__ == "__main__":
    from timeit import timeit

    nums = [random.randint(0, 5000) for _ in range(1500)]
    for sort in ALL:
        print(f"{sort.__name__:<10} {timeit(lambda: sort(nums), number=1) * 1000:8.2f}ms")
