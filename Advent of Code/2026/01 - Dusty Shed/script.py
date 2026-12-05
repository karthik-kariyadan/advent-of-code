from collections import Counter
from math import prod


def part1(num_count: Counter) -> int:
    return prod([int(num) for num, count in num_count.most_common(3)])


def part2(num_count: Counter) -> int:
    return prod([int(num) for num, count in num_count.most_common()[-3:]])


def main() -> None:
    with open("data.txt") as data:
        data = [line.strip() for line in data.readlines()]

    num_count = Counter(data)

    print(f"Part 1: {part1(num_count)}")
    print(f"Part 2: {part2(num_count)}")


if __name__ == '__main__':
    main()
