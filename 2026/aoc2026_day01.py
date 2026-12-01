"""
Advent of Code 2026
Day 01: Dusty Shed
"""

# pylint: skip-file
from collections import Counter
from math import prod

import pytest


def parse_input(file_name: str) -> list[int]:
    with open(file_name, "r", encoding="ascii") as data_file:
        return [int(x) for x in data_file.read().splitlines()]


def day01_part1(data: list[int]) -> int:
    return prod(id for (id, _) in Counter(data).most_common(3))


def day01_part2(data: list[int]) -> int:
    return prod(id for (id, _) in Counter(data).most_common()[:-4:-1])


@pytest.fixture(autouse=True, name="test_data")
def fixture_test_data():
    return parse_input("data/day01_test.txt")


def test_day01_part1(test_data):
    assert day01_part1(test_data) == 186276


def test_day01_part2(test_data):
    assert day01_part2(test_data) == 193050


if __name__ == "__main__":
    input_data = parse_input("data/day01.txt")

    print("Day 01 Part 1:")
    print(day01_part1(input_data))

    print("Day 01 Part 2:")
    print(day01_part2(input_data))
