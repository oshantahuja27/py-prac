import random


def check(guess, secret):
    if guess == secret:
        return "correct"
    return "too low" if guess < secret else "too high"


def main():
    secret = random.randint(1, 100)
    print("guess a number from 1 to 100, you get 7 tries")
    tries = 0
    while tries < 7:
        text = input("guess: ").strip()
        if not text.isdigit():
            print("numbers only")
            continue
        tries += 1
        result = check(int(text), secret)
        print(result)
        if result == "correct":
            print("took", tries, "tries")
            return
    print("out of tries, it was", secret)


if __name__ == "__main__":
    main()
