def hanoi(n, src="a", dst="c", spare="b"):
    if n == 0:
        return []
    return hanoi(n - 1, src, spare, dst) + [(src, dst)] + hanoi(n - 1, spare, dst, src)


def subsets(items):
    if not items:
        return [[]]
    rest = subsets(items[1:])
    return rest + [[items[0], *found] for found in rest]


def queens(size):
    answers = []

    def place(row, cols):
        if row == size:
            answers.append(cols)
            return
        for col in range(size):
            if all(col != c and abs(col - c) != row - r for r, c in enumerate(cols)):
                place(row + 1, cols + [col])

    place(0, [])
    return answers


def solve_sudoku(grid):
    for r in range(9):
        for c in range(9):
            if grid[r][c]:
                continue
            box_r, box_c = r - r % 3, c - c % 3
            used = set(grid[r]) | {row[c] for row in grid}
            used |= {grid[i][j] for i in range(box_r, box_r + 3) for j in range(box_c, box_c + 3)}
            for n in range(1, 10):
                if n not in used:
                    grid[r][c] = n
                    if solve_sudoku(grid):
                        return True
            # undo and go back
            grid[r][c] = 0
            return False
    return True


SUDOKU = """
530070000
600195000
098000060
800060003
400803001
700020006
060000280
000419005
000080079
"""


def read_grid(text):
    return [[int(ch) for ch in line] for line in text.split()]


if __name__ == "__main__":
    print("hanoi 3", len(hanoi(3)), hanoi(3)[:3])
    print("subsets", subsets([1, 2, 3]))
    print("queens 6", queens(6)[0])
    board = read_grid(SUDOKU)
    solve_sudoku(board)
    for row in board:
        print(*row)
