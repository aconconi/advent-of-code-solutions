"""
Advent of Code 2026
Day 01: Dusty Shed
"""

from collections import Counter
from math import prod

import pytest


def parse_input(file_name: str) -> list[int]:
    with open(file_name, "r", encoding="ascii") as data_file:
        return [int(x) for x in data_file.read().splitlines()]


def day01_part1(data: list[int]) -> int:
    return prod(value for value, _ in Counter(data).most_common(3))


def day01_part2(data: list[int]) -> int:
    return prod(value for value, _ in Counter(data).most_common()[:-4:-1])


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day01_part1, "data/day01_test.txt", 186276),
        (day01_part2, "data/day01_test.txt", 193050),
    ],
    ids=["part1", "part2"],
)
def test_day01(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day01.txt")
    print(f"Day 01 Part 1:\n{day01_part1(input_data)}")
    print(f"Day 01 Part 2:\n{day01_part2(input_data)}")
