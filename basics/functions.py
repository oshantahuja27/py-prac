def clamp(value, low, high):
    return max(low, min(high, value))


def mean(values):
    if not values:
        return 0
    return sum(values) / len(values)


def tally(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


print("clamp", clamp(14, 0, 10))
print("mean", mean([2, 4, 6, 8]))
print("tally", tally(["a", "b", "a", "c", "b", "a"]))
