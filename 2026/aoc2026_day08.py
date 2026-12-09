"""
Advent of Code 2026
Day 08: Word Pass
"""

from itertools import count
from math import isqrt

import pytest


def parse_input(file_name: str) -> tuple[str, int, int]:
    with open(file_name, encoding="ascii") as f:
        fields = dict(line.split(": ", 1) for line in f.read().splitlines() if line)
    return (
        fields["Seed"],
        int(fields["Password start"]),
        int(fields["Password length"]),
    )


def char_at(seed: str, position: int) -> str:
    # Character at a 0-based position of the infinitely extended seed.
    # Step n appends seed[n - 1 : 2n - 1] reversed, so every appended
    # character is a copy of an earlier one. We need to follow the
    # copies back until the position falls inside the original seed.
    while position >= len(seed):
        offset = position - len(seed)
        n = (isqrt(8 * offset + 1) - 1) // 2 + 1  # block appended at step n
        k = offset - (n - 1) * n // 2  # index inside that block
        position = 2 * n - 2 - k
    return seed[position]


def day08_part1(puzzle: tuple[str, int, int]) -> str:
    # Just build the extended string until it contains the whole password.
    seed, start, length = puzzle
    first, last = start - 1, start - 1 + length  # 0-based slice bounds
    steps = count(1)
    while len(seed) < last:
        n = next(steps)
        seed += seed[n - 1 : 2 * n - 1][::-1]
    return seed[first:last]


def day08_part2(puzzle: tuple[str, int, int]) -> str:
    # The string would be far too long to build: use char_at instead.
    seed, start, length = puzzle
    first = start - 1 + 100_000_000_000_000  # 0-based
    return "".join(char_at(seed, first + i) for i in range(length))


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day08_part1, "data/day08_test.txt", "dceacbed"),
        (day08_part2, "data/day08_test.txt", "edebcaac"),
    ],
    ids=["part1", "part2"],
)
def test_day08(solve, file_name: str, expected: object) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day08.txt")
    print(f"Day 08 Part 1:\n{day08_part1(input_data)}")
    print(f"Day 08 Part 2:\n{day08_part2(input_data)}")
