class LowBalance(Exception):
    def __init__(self, need, have):
        super().__init__(f"need {need} but only have {have}")
        self.short = need - have


def withdraw(balance, amount):
    if amount <= 0:
        raise ValueError("amount must be positive")
    if amount > balance:
        raise LowBalance(amount, balance)
    return balance - amount


def to_int(text, default=None):
    try:
        return int(text)
    except (TypeError, ValueError):
        return default


if __name__ == "__main__":
    for amount in (30, 500, -1):
        try:
            print("left", withdraw(100, amount))
        except LowBalance as err:
            print("low balance:", err, "short by", err.short)
        except ValueError as err:
            print("bad amount:", err)
        else:
            print("went through")
        finally:
            print("checked", amount)

    print(to_int("12"), to_int("abc", 0), to_int(None, -1))
