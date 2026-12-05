from math import ceil


def get_num_of_instructions(barcode: str) -> int:
    instructions = ""

    for char in barcode:
        instructions += char

        if (instructions * ceil(len(barcode) / len(instructions)))[:len(barcode)] == barcode:
            return len(instructions)

    return -1


def get_best_barcode(barcode: str) -> str:
    new_barcode = barcode
    num_of_questions = len([char for char in barcode if char == "?"])

    print(num_of_questions)

    return new_barcode


COLOURS = ["r", "o", "y", "g", "b", "v"]

with open("data..txt") as data:
    BARCODES = [barcode.strip() for barcode in data.read().split("\n")]

BARCODES = ["rgbrgbrgbr", "?rv", "o??v???y", "??bg?v??", "??b?????", "???"]

print([(get_num_of_instructions(barcode), get_best_barcode(barcode)) for barcode in BARCODES])
