"""
Advent of Code 2026
Day 04: Perilous Pier
"""

import pytest


def parse_input(file_name: str) -> list[str]:
    with open(file_name, "r", encoding="ascii") as data_file:
        return data_file.read().splitlines()


def len_shortest_sequence(barcode: str) -> int:
    def count_known_colors(s: str) -> int:
        return len(set(s) - {"?"})

    def is_period(i: int) -> bool:
        return all(count_known_colors(barcode[r::i]) <= 1 for r in range(i))

    return next(i for i in range(1, len(barcode) + 1) if is_period(i))


def day04_part1(data: list[str]) -> int:
    return sum(len_shortest_sequence(barcode) for barcode in data)


def day04_part2(data: list[str]) -> int:
    return len_shortest_sequence("".join(data))


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        pytest.param(day04_part1, "data/day04_test_part1.txt", 16, id="part1"),
        pytest.param(day04_part1, "data/day04_test_part1.txt", 16, id="part2"),
    ],
)
def test_day04(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day04.txt")
    print(f"Day 01 Part 1:\n{day04_part1(input_data)}")
    print(f"Day 01 Part 2:\n{day04_part2(input_data)}")
