import random

WORDS = ["python", "notebook", "library", "function", "variable", "laptop", "monsoon", "cricket"]
LIVES = 7


class Hangman:
    def __init__(self, word):
        self.word = word
        self.guessed = set()

    @property
    def lives(self):
        return LIVES - len(self.guessed - set(self.word))

    @property
    def won(self):
        return set(self.word) <= self.guessed

    def guess(self, letter):
        if len(letter) != 1 or not letter.isalpha():
            return "one letter please"
        if letter in self.guessed:
            return "already tried that"
        self.guessed.add(letter)
        return "nice" if letter in self.word else "nope"

    def shown(self):
        return " ".join(ch if ch in self.guessed else "_" for ch in self.word)


def main():
    game = Hangman(random.choice(WORDS))
    while game.lives and not game.won:
        print(f"\n{game.shown()}   lives {game.lives}   tried {' '.join(sorted(game.guessed))}")
        print(game.guess(input("letter: ").strip().lower()))
    print("\nyou got it," if game.won else "\nno lives left,", "the word was", game.word)


if __name__ == "__main__":
    main()
