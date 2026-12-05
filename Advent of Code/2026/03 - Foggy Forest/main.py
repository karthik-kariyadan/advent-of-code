from itertools import combinations


def get_trees(grid: list[str]) -> set[tuple[int, int]]:
    return {(column, row) for column in range(len(grid)) for row in range(len(grid)) if grid[row][column] == "#"}


def part1(grid: list[str]) -> int:
    trees = get_trees(grid)
    squares = 0

    for column, row in trees:
        max_square_size = min(len(grid) - row, len(grid) - column)

        for side_length in range(1, max_square_size):
            corners = {
                (column, row),
                (column + side_length, row),
                (column, row + side_length),
                (column + side_length, row + side_length)
            }

            if corners <= trees:
                squares += 1

    return squares


def part2(grid: list[str]) -> int:
    trees = get_trees(grid)
    squares = 0

    for (x1, y1), (x2, y2) in combinations(trees, 2):
        if x1 > x2:
            x1, x2, y1, y2 = x2, x1, y2, y1

        dx, dy = x2 - x1, y2 - y1

        if dx > 0 and dy <= 0:
            corner3 = (x1 - dy, y1 + dx)
            corner4 = (x2 - dy, y2 + dx)

            if {corner3, corner4} <= trees:
                squares += 1

    return squares


def main() -> None:
    with open("data.txt") as data:
        grid: list[str] = [line.strip() for line in data.readlines()]

    print(f"Part 1: {part1(grid)}")
    print(f"Part 2: {part2(grid)}")


if __name__ == '__main__':
    main()
