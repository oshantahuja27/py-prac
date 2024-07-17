PAIRS = {")": "(", "]": "[", "}": "{"}


def balanced(text):
    stack = []
    for ch in text:
        if ch in PAIRS.values():
            stack.append(ch)
        elif ch in PAIRS and (not stack or stack.pop() != PAIRS[ch]):
            return False
    return not stack


def next_greater(values):
    out = [None] * len(values)
    waiting = []
    for i, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            out[waiting.pop()] = value
        waiting.append(i)
    return out


class MinStack:
    def __init__(self):
        self.items = []

    def push(self, value):
        low = min(value, self.items[-1][1]) if self.items else value
        self.items.append((value, low))

    def pop(self):
        return self.items.pop()[0]

    def low(self):
        return self.items[-1][1]


class TwoStackQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def put(self, value):
        self.inbox.append(value)

    def take(self):
        # refill only when empty
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        if not self.outbox:
            raise IndexError("queue is empty")
        return self.outbox.pop()


if __name__ == "__main__":
    print(balanced("{[()]}"), balanced("(]"), balanced("(("))
    print(next_greater([2, 1, 5, 3, 4]))
    queue = TwoStackQueue()
    for n in range(3):
        queue.put(n)
    print(queue.take(), queue.take())
