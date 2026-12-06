# from itertools import product
# from math import ceil
#
# COLOURS = [char for char in "roybgv"]
#
#
# def get_num_of_instructions(barcode: str) -> int:
#     instructions = ""
#
#     for char in barcode:
#         instructions += char
#
#         if (instructions * ceil(len(barcode) / len(instructions)))[:len(barcode)] == barcode:
#             return len(instructions)
#
#     return -1
#
#
# def get_best_barcode(barcode: str) -> str:
#     new_barcodes: dict[int, str] = {get_num_of_instructions(barcode): barcode}
#     questions: list[int] = [i for i, char in enumerate(barcode) if char == "?"]
#     question_combinations = list(product(COLOURS, repeat=len(questions)))
#
#     for combination in question_combinations:
#         new_barcode = barcode
#
#         for char in combination:
#             new_barcode = new_barcode.replace("?", char, 1)
#
#         new_barcodes[get_num_of_instructions(new_barcode)] = new_barcode
#
#         if len(questions) > 0 and get_num_of_instructions(new_barcode) == (len(set(barcode)) - 1):
#             break
#
#     best_barcode = new_barcodes[min(new_barcodes)]
#
#     return best_barcode
#
#
# def part1(barcodes: list[str]) -> int:
#     total_instructions = 0
#
#     for barcode in barcodes:
#         total_instructions += get_num_of_instructions(get_best_barcode(barcode))
#
#     return total_instructions
#
#
# def main() -> None:
#     with open("data..txt") as data:
#         barcodes = [barcode.strip() for barcode in data.read().split("\n")]
#
#     print(f"Part 1: {part1(barcodes)}")
#
#
# if __name__ == '__main__':
#     main()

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
