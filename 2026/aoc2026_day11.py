"""
Advent of Code 2026
Day 11:
"""

from collections import Counter
from functools import reduce
from math import inf
from typing import TypeVar

import pytest

# (lo, hi), both ends included; unbounded ends are -inf or inf
Interval = tuple[int | float, int | float]

# An int gives an int, the float infinities give a float infinity
Value = TypeVar("Value", int, float)


def parse_input(file_name: str) -> list[str]:
    with open(file_name, encoding="ascii") as f:
        return f.read().splitlines()


def execute(acc: Value, line: str) -> Value:
    instruction, _, condition = line.partition(" if ")
    if condition:
        _, comparison, limit = condition.split()
        if not (acc < int(limit) if comparison == "<" else acc > int(limit)):
            return acc
    match instruction.split():
        case ["acc", "=", "acc", "+", value]:
            return acc + int(value)
        case ["acc", "=", value, "-", "acc"]:
            return int(value) - acc
        case _:
            raise ValueError(f"unknown instruction: {line}")


def execute_interval(interval: Interval, line: str) -> list[Interval]:
    low, high = interval
    parts = [interval]
    _, _, condition = line.partition(" if ")
    if condition:
        _, comparison, limit = condition.split()
        cut = int(limit) if comparison == "<" else int(limit) + 1
        parts = [(low, min(high, cut - 1)), (max(low, cut), high)]
    return [
        (min(after), max(after))
        for start, end in parts
        if start <= end
        for after in [(execute(start, line), execute(end, line))]
    ]


def day11_part1(lines: list[str]) -> int:
    return reduce(execute, lines, 2026)


def day11_part2(lines: list[str]) -> int:
    interval_counts = Counter({(-inf, inf): 1})
    for line in lines:
        next_counts: Counter[Interval] = Counter()
        for interval, count in interval_counts.items():
            for image in execute_interval(interval, line):
                next_counts[image] += count
        interval_counts = next_counts
    return sum(
        count for (low, high), count in interval_counts.items() if low <= 2026 <= high
    )


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day11_part1, "data/day11_test.txt", 3545),
        (day11_part2, "data/day11_test.txt", 40),
    ],
    ids=["part1", "part2"],
)
def test_day11(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day11.txt")
    print(f"Day 11 Part 1:\n{day11_part1(input_data)}")
    print(f"Day 11 Part 2:\n{day11_part2(input_data)}")
