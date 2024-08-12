import operator
import re

OPS = {
    "+": (1, operator.add),
    "-": (1, operator.sub),
    "*": (2, operator.mul),
    "/": (2, operator.truediv),
    "%": (2, operator.mod),
    "^": (4, operator.pow),
}
NEGATE = 3


class Parser:
    def __init__(self, text):
        self.tokens = re.findall(r"\d+\.?\d*|\.\d+|\S", text)
        self.pos = 0

    def peek(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None

    def take(self):
        token = self.peek()
        self.pos += 1
        return token

    def atom(self):
        token = self.take()
        if token is None:
            raise ValueError("ended too early")
        if token == "-":
            return -self.expr(NEGATE)
        if token == "(":
            value = self.expr(1)
            if self.take() != ")":
                raise ValueError("missing )")
            return value
        try:
            return float(token)
        except ValueError:
            raise ValueError(f"didnt expect {token}") from None

    def expr(self, level):
        left = self.atom()
        while self.peek() in OPS and OPS[self.peek()][0] >= level:
            rank, func = OPS[self.take()]
            # power goes right to left
            right = self.expr(rank if func is operator.pow else rank + 1)
            left = func(left, right)
        return left


def calc(text):
    parser = Parser(text)
    value = parser.expr(1)
    if parser.peek() is not None:
        raise ValueError(f"didnt expect {parser.peek()}")
    return int(value) if isinstance(value, float) and value.is_integer() else value


def main():
    print("type a sum, or q to quit")
    while True:
        text = input("> ").strip()
        if text == "q":
            break
        if not text:
            continue
        try:
            print(calc(text))
        except ZeroDivisionError:
            print("cant divide by zero")
        except (ValueError, OverflowError) as err:
            print(err)


if __name__ == "__main__":
    main()
