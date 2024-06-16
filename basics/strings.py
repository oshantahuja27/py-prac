line = "  the quick brown fox jumps  "
clean = line.strip()

print("title", clean.title())
print("words", clean.split())
print("joined", "-".join(clean.split()))
print("replace", clean.replace("quick", "slow"))
print("find fox", clean.find("fox"))
print("reversed", clean[::-1])
print("every 2nd", clean[::2])

price = 1234.5678
print(f"rounded {price:.2f}")
print(f"commas {price:,.1f}")
print(f"padded [{'hi':>6}] [{'hi':<6}] [{'hi':^6}]")
print(f"binary {10:b} hex {255:x} percent {0.256:.1%}")

print("is digit", "42".isdigit(), "4.2".isdigit())
print("starts", clean.startswith("the"), "ends", clean.endswith("fox"))


def is_palindrome(text):
    letters = [ch.lower() for ch in text if ch.isalnum()]
    return letters == letters[::-1]


def vowels(text):
    return sum(ch in "aeiou" for ch in text.lower())


print("palindrome", is_palindrome("never odd or even"), is_palindrome("python"))
print("vowels", vowels(clean))
