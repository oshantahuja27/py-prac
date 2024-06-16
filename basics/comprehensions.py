scores = {"ana": 81, "raj": 74, "li": 93, "sam": 58}
grid = [[1, 2, 3], [4, 5, 6]]

print("passed", [name for name, score in scores.items() if score >= 60])
print("grades", {name: "a" if score > 80 else "b" for name, score in scores.items()})
print("flat", [n for row in grid for n in row])
print("flipped", [[row[i] for row in grid] for i in range(3)])
print("first letters", {name[0] for name in scores})
print("sum of squares", sum(n * n for n in range(10)))
print("coords", [(x, y) for x in range(3) for y in range(3) if x != y])
print("any fail", any(s < 60 for s in scores.values()))
print("all pass", all(s >= 60 for s in scores.values()))
