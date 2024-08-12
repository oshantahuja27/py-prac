def coin_change(coins, target):
    best = [0] + [None] * target
    for amount in range(1, target + 1):
        options = [best[amount - c] for c in coins if c <= amount and best[amount - c] is not None]
        if options:
            best[amount] = min(options) + 1
    return best[target]


def knapsack(items, limit):
    # go backwards so items arent reused
    best = [0] * (limit + 1)
    for weight, value in items:
        for room in range(limit, weight - 1, -1):
            best[room] = max(best[room], best[room - weight] + value)
    return best[limit]


def lcs(a, b):
    table = [[""] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a, start=1):
        for j, y in enumerate(b, start=1):
            if x == y:
                table[i][j] = table[i - 1][j - 1] + x
            else:
                table[i][j] = max(table[i - 1][j], table[i][j - 1], key=len)
    return table[-1][-1]


def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        prev, row = row, [i]
        for j, y in enumerate(b, start=1):
            row.append(min(prev[j] + 1, row[-1] + 1, prev[j - 1] + (x != y)))
    return row[-1]


def max_subarray(values):
    best = current = values[0]
    for value in values[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best


if __name__ == "__main__":
    print("coins for 11", coin_change([1, 2, 5], 11))
    print("knapsack", knapsack([(1, 1), (3, 4), (4, 5), (5, 7)], 7))
    print("lcs", lcs("abcbdab", "bdcaba"))
    print("edits", edit_distance("kitten", "sitting"))
    print("max run", max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
