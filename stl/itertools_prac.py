import operator
from functools import partial, reduce
from itertools import accumulate, chain, combinations, count, cycle, groupby, islice, pairwise, permutations, product


def run_length(text):
    return [(ch, len(list(group))) for ch, group in groupby(text)]


def biggest_jump(values):
    return max(b - a for a, b in pairwise(values))


def pair_sums(values, target):
    return [pair for pair in combinations(values, 2) if sum(pair) == target]


if __name__ == "__main__":
    print("run length", run_length("aaabccd"))
    print("biggest jump", biggest_jump([1, 4, 5, 11]))
    print("pairs to 7", pair_sums([1, 2, 5, 6, 3, 4], 7))
    print("running total", list(accumulate([1, 2, 3, 4])))
    print("running product", list(accumulate([1, 2, 3, 4], operator.mul)))
    print("dice sevens", sum(1 for a, b in product(range(1, 7), repeat=2) if a + b == 7))
    print("orders", ["".join(p) for p in permutations("abc")])
    print("chained", list(chain([1], [2, 3])))
    print("odds", list(islice(count(1, 2), 5)))
    print("turns", list(islice(cycle(["x", "o"]), 5)))
    print("reduce", reduce(operator.mul, range(1, 6)))
    print("partial", partial(int, base=2)("1010"))
