from math import isqrt


def binary(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def first_at_least(values, target):
    low, high = 0, len(values)
    while low < high:
        mid = (low + high) // 2
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def two_sum(values, target):
    seen = {}
    for i, value in enumerate(values):
        if target - value in seen:
            return seen[target - value], i
        seen[value] = i
    return None


def longest_unique(text):
    # sliding window over the text
    last, start, best = {}, 0, ""
    for i, ch in enumerate(text):
        if last.get(ch, -1) >= start:
            start = last[ch] + 1
        last[ch] = i
        if i - start + 1 > len(best):
            best = text[start : i + 1]
    return best


def primes(limit):
    keep = [False, False] + [True] * (limit - 1)
    for n in range(2, isqrt(limit) + 1):
        if keep[n]:
            for multiple in range(n * n, limit + 1, n):
                keep[multiple] = False
    return [n for n, ok in enumerate(keep[: limit + 1]) if ok]


if __name__ == "__main__":
    nums = [1, 3, 5, 5, 8, 13]
    print(binary(nums, 8), binary(nums, 4), first_at_least(nums, 5))
    print(two_sum([2, 7, 11, 15], 9))
    print(longest_unique("abcabcbb"))
    print(primes(30))
