"""
Advent of Code 2026
Day 05: Rhythmic Factory
"""

from functools import reduce
from itertools import product

import pytest


def parse_input(file_name: str) -> list[str]:
    with open(file_name, "r", encoding="ascii") as f:
        return f.read().split()


def press(value: int, button: str, max_len: int | None = None) -> int:
    match button[1:-1]:
        case "oct":
            new = int(f"{value:o}")
        case "bksp":
            new = int(str(value)[:-1] or 0)
        case s if "->" in s:
            a, b = s.split("->")
            new = int(str(value).replace(a, b))
        case s if s.startswith("*"):
            new = value * int(s[1:])
        case s if s.startswith("/"):
            new = value // int(s[1:])
        case s:
            new = int(str(value) + s)
    if max_len is not None and len(str(new)) > max_len:
        return value
    return new


def day05_part1(buttons: list[str]) -> int:
    reached = {reduce(press, seq, 0) for seq in product(buttons, repeat=3)}
    return sum(reached)


def day05_part2(buttons: list[str]) -> int:
    seen = {0}
    stack = [0]
    while stack:
        value = stack.pop()
        for button in buttons:
            new = press(value, button, max_len=4)
            if new not in seen:
                seen.add(new)
                stack.append(new)
    return sum(seen)


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day05_part1, "data/day05_test.txt", 4268),
        (day05_part2, "data/day05_test.txt", 35332647),
    ],
    ids=["part1", "part2"],
)
def test_day05(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day05.txt")
    print(f"Day 05 Part 1:\n{day05_part1(input_data)}")
    print(f"Day 05 Part 2:\n{day05_part2(input_data)}")
