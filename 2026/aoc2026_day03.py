"""
Advent of Code 2026
Day 03: Foggy Forest
"""

from itertools import combinations

import pytest

Point = tuple[int, int]


def parse_input(file_name: str) -> set[Point]:
    with open(file_name, "r", encoding="ascii") as data_file:
        return {
            (x, y)
            for y, row in enumerate(data_file.read().splitlines())
            for x, c in enumerate(row)
            if c == "#"
        }


def day03_part1(points: set[Point]) -> int:
    squares = 0
    for p1, p2 in combinations(points, 2):
        (x1, y1), (x2, y2) = sorted((p1, p2))
        if y1 == y2:
            dx = x2 - x1
            p3 = (x1, y1 + dx)
            p4 = (x2, y2 + dx)
            if p3 in points and p4 in points:
                squares += 1
    return squares


def day03_part2(points: set[Point]) -> int:
    squares = 0
    for p1, p2 in combinations(points, 2):
        (x1, y1), (x2, y2) = sorted((p1, p2))
        dx, dy = x2 - x1, y2 - y1
        # Of the 4 rotations of a side, only one has dx > 0 and dy >= 0:
        # this way each square is counted exactly once
        if dx > 0 and dy >= 0:
            wx, wy = -dy, dx  # side rotated by 90°
            p3 = (x1 + wx, y1 + wy)
            p4 = (x2 + wx, y2 + wy)
            if p3 in points and p4 in points:
                squares += 1
    return squares


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        pytest.param(day03_part1, "data/day03_test_part1_1.txt", 1, id="part1-1"),
        pytest.param(day03_part1, "data/day03_test_part1_2.txt", 2, id="part1-2"),
        pytest.param(day03_part1, "data/day03_test_part1_3.txt", 5, id="part1-3"),
        pytest.param(day03_part1, "data/day03_test_part1_4.txt", 30, id="part1-4"),
        pytest.param(day03_part2, "data/day03_test_part2_1.txt", 5, id="part2-1"),
        pytest.param(day03_part2, "data/day03_test_part2_2.txt", 196, id="part2-2"),
    ],
)
def test_day03(solve, file_name: str, expected: int) -> None:
    """Check both parts against the example files."""
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day03.txt")
    print(f"Day 03 Part 1:\n{day03_part1(input_data)}")
    print(f"Day 03 Part 2:\n{day03_part2(input_data)}")
