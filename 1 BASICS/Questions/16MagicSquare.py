def main():
    grid = [
        [7, 1, 4, 5, 6],
        [2, 5, 1, 6, 4],
        [1, 5, 4, 3, 2],
        [1, 2, 7, 3, 4]
    ]

    print(largestMagicSquare(grid))


def largestMagicSquare(grid):
    m = len(grid)
    n = len(grid[0])

    for length in range(min(m, n), 2, -1):
        for i in range(0, m - length + 1, 1):
            for j in range(0, n - length + 1, 1):
                if check(grid, i, j, length):
                    return length

    return 1


def check(g, r, c, length):
    target = 0
    for y in range(0, length, 1):
        target = target + g[r][c + y]

    # check rows
    for x in range(r, r + length, 1):
        s = 0
        for y in range(c, c + length, 1):
            s = s + g[x][y]
        if s != target:
            return False

    # check columns
    for y in range(c, c + length, 1):
        s = 0
        for x in range(r, r + length, 1):
            s = s + g[x][y]
        if s != target:
            return False

    # primary diagonal
    d1 = 0
    for k in range(0, length, 1):
        d1 = d1 + g[r + k][c + k]
    if d1 != target:
        return False

    # secondary diagonal
    d2 = 0
    for k in range(0, length, 1):
        d2 = d2 + g[r + k][c + (length - 1 - k)]
    if d2 != target:
        return False

    return True


main()
