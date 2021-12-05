"""
    Advent of Code 2021
    Day 02: Dive!
"""

import pytest


def day02_part01(data):
    hpos = 0
    depth = 0
    for cmd, val in data:
        if cmd == "forward":
            hpos += val
        else:
            depth += val if cmd == "down" else -val
    return hpos * depth


def day02_part02(data):
    hpos = 0
    depth = 0
    aim = 0
    for cmd, val in data:
        if cmd == "forward":
            hpos += val
            depth += aim * val
        else:
            aim += val if cmd == "down" else -val
    return hpos * depth


@pytest.fixture(name="test_data")
def fixture_test_data():
    return [
        ("forward", 5),
        ("down", 5),
        ("forward", 8),
        ("up", 3),
        ("down", 8),
        ("forward", 2),
    ]


def test_day02_part1(test_data):
    assert day02_part01(test_data) == 150


def test_day02_part2(test_data):
    assert day02_part02(test_data) == 900


if __name__ == "__main__":
    with open("data/day02.txt", "r", encoding="ascii") as data_file:
        lines = data_file.readlines()
        input_data = []
        for line in lines:
            command, value = line.split()
            input_data.append((command, int(value)))

    # Part 1
    print("Day 02 Part 1:")
    print(day02_part01(input_data))

    # Part 2
    print("Day 02 Part 2:")
    print(day02_part02(input_data))
