a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7}

print("union", a | b)
print("intersect", a & b)
print("only a", a - b)
print("xor", a ^ b)

words = ["dough", "flour", "dough", "salt", "flour", "yeast"]
print("unique words", set(words))
print("count unique", len(set(words)))
