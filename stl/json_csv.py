import csv
import io
import json

RAW = """name,subject,marks
ana,maths,81
raj,maths,74
ana,physics,67
raj,physics,90
"""


def read_marks(text):
    rows = csv.DictReader(io.StringIO(text))
    return [{**row, "marks": int(row["marks"])} for row in rows]


def averages(rows):
    marks = {}
    for row in rows:
        marks.setdefault(row["name"], []).append(row["marks"])
    return {name: sum(found) / len(found) for name, found in marks.items()}


def to_csv(rows):
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


if __name__ == "__main__":
    rows = read_marks(RAW)
    print(json.dumps(averages(rows), indent=2))
    print("same after round trip", to_csv(rows) == RAW)
    print(json.loads('{"ok": true, "items": [1, null]}'))
