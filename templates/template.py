"""
Advent of Code 2026
Day 00:
"""

# pylint: skip-file
import pytest


def parse_input(file_name: str) -> list[str]:
    with open(file_name, encoding="ascii") as f:
        return f.read().splitlines()


def day00_part1(data: list[str]) -> int | None:
    return None


def day00_part2(data: list[str]) -> int | None:
    return None


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day00_part1, "data/day00_test.txt", None),
        (day00_part2, "data/day00_test.txt", None),
    ],
    ids=["part1", "part2"],
)
def test_day00(solve, file_name: str, expected: int | None) -> None:
    if expected is None:
        pytest.skip("expected non ancora definito")
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day00.txt")
    print(f"Day 00 Part 1:\n{day00_part1(input_data)}")
    print(f"Day 00 Part 2:\n{day00_part2(input_data)}")
