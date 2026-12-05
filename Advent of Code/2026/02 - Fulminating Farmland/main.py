from typing import Callable

COLORS = "roygbv"
WAYPOINTS: dict[str, int] = {colour: i for i, colour in enumerate(COLORS)}


def get_distance(current_waypoint: str, target_waypoint: str) -> int:
    return (WAYPOINTS[target_waypoint] - WAYPOINTS[current_waypoint]) % 6 or 6


def part1(instructions: str) -> int:
    current_waypoint = "r"
    distance = 0

    for instruction in instructions:
        distance += get_distance(current_waypoint, instruction)
        current_waypoint = instruction

    return distance


def part2(instructions: str) -> int:
    order_by_distance: Callable = lambda instruction: get_distance("r", instruction)
    ordered_instructions = "".join(sorted(instructions, key=order_by_distance, reverse=True))

    return part1(ordered_instructions)


def main() -> None:
    with open("data.txt") as data:
        instructions = data.read()

    print(f"Part 1: {part1(instructions)}")
    print(f"Part 2: {part2(instructions)}")


if __name__ == '__main__':
    main()
