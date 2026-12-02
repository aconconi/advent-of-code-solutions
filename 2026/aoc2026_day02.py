"""
Advent of Code 2026
Day 02: Fulminating Farmland
"""

from collections import Counter
from itertools import pairwise

import pytest

WAYPOINTS = "roygbv"


def parse_input(file_name: str) -> str:
    with open(file_name, "r", encoding="ascii") as data_file:
        return data_file.read().splitlines()[0]


def day02_part1(data: str) -> int:
    position = {w: i for i, w in enumerate(WAYPOINTS)}
    dist = {
        (a, b): (position[b] - position[a] - 1) % len(WAYPOINTS) + 1
        for a in WAYPOINTS
        for b in WAYPOINTS
    }
    return sum(dist[a, b] for a, b in pairwise(WAYPOINTS[0] + data))


def day02_part2(data: str) -> int:
    count = Counter(data)
    farthest_first = WAYPOINTS[0] + WAYPOINTS[:0:-1]
    return day02_part1("".join(w * count[w] for w in farthest_first))


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day02_part1, "data/day02_test_part1.txt", 16),
        (day02_part2, "data/day02_test_part2.txt", 321),
    ],
    ids=["part1", "part2"],
)
def test_day02(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day02.txt")
    print(f"Day 02 Part 1:\n{day02_part1(input_data)}")
    print(f"Day 02 Part 2:\n{day02_part2(input_data)}")
