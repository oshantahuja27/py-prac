import csv
import sys
from collections import defaultdict
from datetime import date
from pathlib import Path

STORE = Path(__file__).with_name("expenses.csv")
FIELDS = ["day", "amount", "kind", "note"]


def load(path=STORE):
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as file:
        return [{**row, "amount": float(row["amount"])} for row in csv.DictReader(file)]


def add(amount, kind, note="", path=STORE, day=None):
    fresh = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, FIELDS)
        if fresh:
            writer.writeheader()
        writer.writerow({"day": day or date.today().isoformat(), "amount": amount, "kind": kind, "note": note})


def totals(rows):
    out = defaultdict(float)
    for row in rows:
        out[row["kind"]] += row["amount"]
    return dict(sorted(out.items(), key=lambda pair: -pair[1]))


def report(rows):
    spent = totals(rows)
    if not spent:
        return "nothing spent yet"
    top = max(spent.values())
    lines = [f"{kind:<10} {value:>9.2f} {'#' * round(20 * value / top)}" for kind, value in spent.items()]
    return "\n".join(lines + [f"{'total':<10} {sum(spent.values()):>9.2f}"])


def main(argv):
    if len(argv) >= 3 and argv[0] == "add":
        try:
            amount = float(argv[1])
        except ValueError:
            print("amount should be a number")
            return
        add(amount, argv[2], " ".join(argv[3:]))
    elif argv and argv[0] != "report":
        print("use add <amount> <kind> [note] or report")
        return
    print(report(load()))


if __name__ == "__main__":
    main(sys.argv[1:])
