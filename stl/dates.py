from datetime import date, datetime, timedelta


def days_between(a, b):
    return abs((date.fromisoformat(b) - date.fromisoformat(a)).days)


def next_weekday(start, weekday):
    # monday is 0
    return start + timedelta(days=(weekday - start.weekday() - 1) % 7 + 1)


def age_on(born, today):
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))


if __name__ == "__main__":
    print("days", days_between("2024-01-01", "2024-03-01"))
    print("next friday", next_weekday(date.today(), 4))
    print("age", age_on(date(2004, 8, 20), date(2024, 8, 19)))
    print("parsed", datetime.strptime("5 jul 2024 18:30", "%d %b %Y %H:%M"))
    print("pretty", datetime(2024, 7, 5, 18, 30).strftime("%a %d %b, %I:%M %p").lower())
