def fizzbuzz(limit):
    out = []
    for n in range(1, limit + 1):
        word = ("fizz" if n % 3 == 0 else "") + ("buzz" if n % 5 == 0 else "")
        out.append(word or str(n))
    return out


def collatz(n):
    steps = [n]
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps.append(n)
    return steps


def pyramid(rows):
    return "\n".join(" " * (rows - i) + "*" * (2 * i - 1) for i in range(1, rows + 1))


if __name__ == "__main__":
    print(" ".join(fizzbuzz(15)))
    print("collatz 13", collatz(13))
    print(pyramid(4))

    for i, name in enumerate(["ana", "raj", "li"], start=1):
        print(i, name)
    for name, score in zip(["ana", "raj"], [81, 74]):
        print(name, score)

    # else runs when no break
    for n in range(2, 10):
        for d in range(2, n):
            if n % d == 0:
                break
        else:
            print("prime", n)
