from string import ascii_lowercase as LETTERS


def shift(ch, by):
    low = ch.lower()
    if low not in LETTERS:
        return ch
    moved = LETTERS[(LETTERS.index(low) + by) % 26]
    return moved.upper() if ch.isupper() else moved


def caesar(text, by):
    return "".join(shift(ch, by) for ch in text)


def vigenere(text, key, undo=False):
    out, i = [], 0
    for ch in text:
        if ch.lower() in LETTERS:
            by = LETTERS.index(key[i % len(key)].lower())
            out.append(shift(ch, -by if undo else by))
            i += 1
        else:
            out.append(ch)
    return "".join(out)


def crack_caesar(text):
    # common english letters score higher
    def score(guess):
        return sum(12 - "etaoinshrdlu".index(ch) for ch in guess.lower() if ch in "etaoinshrdlu")

    return max((caesar(text, by) for by in range(26)), key=score)


if __name__ == "__main__":
    secret = caesar("meet me at the station after lunch", 9)
    print(secret)
    print(crack_caesar(secret))
    hidden = vigenere("attack at dawn", "lemon")
    print(hidden, "|", vigenere(hidden, "lemon", undo=True))
