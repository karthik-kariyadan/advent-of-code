def get_num_of_instructions(barcode) -> int:
    for num in range(1, len(barcode) + 1):
        instructions = [None] * num
        valid = True

        for i, char in enumerate(barcode):
            if char == "?":
                continue

            index = i % num

            if instructions[index] is None:
                instructions[index] = char
            elif instructions[index] != char:
                valid = False
                break

        if valid:
            return num

    return -1


def part1(barcodes: list[str]) -> int:
    return sum(get_num_of_instructions(barcode) for barcode in barcodes)


def part2(barcodes: list[str]) -> int:
    return get_num_of_instructions("".join(barcodes))


def main() -> None:
    with open("data..txt") as data:
        barcodes = [barcode.strip() for barcode in data.read().split("\n")]

    print(f"Part 1: {part1(barcodes)}")
    print(f"Part 2: {part2(barcodes)}")


if __name__ == '__main__':
    main()
