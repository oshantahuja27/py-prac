from dataclasses import dataclass
from functools import total_ordering
from math import pi


class Shape:
    def area(self):
        raise NotImplementedError

    def __repr__(self):
        return f"{type(self).__name__.lower()} with area {self.area():.2f}"


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value < 0:
            raise ValueError("radius cant be negative")
        self._radius = value

    def area(self):
        return pi * self.radius**2


class Rect(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side):
        return cls(side, side)

    def area(self):
        return self.width * self.height


@total_ordering
@dataclass
class Money:
    rupees: int
    paise: int = 0

    def total(self):
        return self.rupees * 100 + self.paise

    def __add__(self, other):
        return Money(*divmod(self.total() + other.total(), 100))

    def __eq__(self, other):
        return self.total() == other.total()

    def __lt__(self, other):
        return self.total() < other.total()


class Account:
    count = 0

    def __init__(self, owner):
        Account.count += 1
        self.owner = owner
        self.log = []

    def deposit(self, amount):
        self.log.append(amount)
        return self

    def __len__(self):
        return len(self.log)

    def __iter__(self):
        return iter(self.log)


if __name__ == "__main__":
    shapes = [Circle(2), Rect(3, 4), Rect.square(5)]
    print(sorted(shapes, key=lambda s: s.area()))
    print(Money(4, 75) + Money(2, 50), Money(1) < Money(1, 1))
    acc = Account("ana").deposit(50).deposit(20)
    print(acc.owner, len(acc), sum(acc), "accounts", Account.count)
