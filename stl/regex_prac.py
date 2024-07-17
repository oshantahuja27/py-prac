import re

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
LOG = re.compile(r"(?P<time>\d\d:\d\d) (?P<level>\w+) (?P<text>.+)")


def emails(text):
    return EMAIL.findall(text)


def snake_case(name):
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name).lower()


def parse_log(line):
    match = LOG.fullmatch(line)
    return match.groupdict() if match else None


def mask_digits(text, keep=4):
    return re.sub(rf"\d(?=(?:\D*\d){{{keep}}})", "*", text)


if __name__ == "__main__":
    print(emails("write to a.b@mail.com or hi@site.co.in, not me@nowhere"))
    print(snake_case("getUserName2Go"))
    print(parse_log("10:42 warn disk almost full"))
    print(mask_digits("4111 2222 3333 4444"))
    print(re.split(r"[,;]\s*", "a, b;c,  d"))
