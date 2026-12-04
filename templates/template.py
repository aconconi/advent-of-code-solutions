"""
Advent of Code 2026
Day 00:
"""

# pylint: skip-file
import pytest


def parse_input(file_name: str) -> list[str]:
    with open(file_name, "r", encoding="ascii") as data_file:
        return data_file.read().splitlines()


def day00_part1(data: list[str]) -> None:
    print(data)
    pass


def day00_part2(data: list[str]) -> None:
    pass


"""
@pytest.fixture(autouse=True, name="test_data")
@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day00_part1, "data/day00_test.txt", ...),
        (day00_part2, "data/day00_test.txt", ...),
    ],
    ids=["part1", "part2"],
)
def test_day00(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected

"""


if __name__ == "__main__":
    input_data = parse_input("data/day00.txt")
    print(f"Day 01 Part 1:\n{day00_part1(input_data)}")
    print(f"Day 01 Part 2:\n{day00_part2(input_data)}")
