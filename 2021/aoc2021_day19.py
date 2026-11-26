"""
Advent of Code 2021
Day 19: Beacon Scanner
"""

from collections import Counter
from copy import deepcopy
from itertools import chain, combinations

import pytest


def parse_input(file_name: str) -> list[list[list[int]]]:
    with open(file_name, "r", encoding="ascii") as data_file:
        raw_scanners = data_file.read().strip().split("\n\n")

    def parse_scanner(raw_scanner):
        return [
            [int(d) for d in line.strip().split(",")]
            for line in raw_scanner.splitlines()[1:]
        ]

    return [parse_scanner(raw_scanner) for raw_scanner in raw_scanners]


def check_if_scanners_overlap(
    scanners, base: int, to_check: int
) -> tuple[list[int], list[tuple[int, int]]]:
    base_scanner = scanners[base]
    scanner_to_check = scanners[to_check]
    offsets, orientation = [], []

    for base_i in range(3):
        for sign, dir in [(1, 0), (-1, 0), (1, 1), (-1, 1), (1, 2), (-1, 2)]:
            diffs = [
                b0[base_i] - sign * b1[dir]
                for b1 in scanner_to_check
                for b0 in base_scanner
            ]
            offset, count = Counter(diffs).most_common(1)[0]
            if count >= 12:
                offsets.append(offset)
                orientation.append((sign, dir))

    return offsets, orientation


def find_overlapping(
    scanners, scanner: int, to_check: list[int]
) -> tuple[int, list[int], list[tuple[int, int]]]:
    for other in to_check:
        offsets, orientation = check_if_scanners_overlap(scanners, scanner, other)
        if offsets:
            return other, offsets, orientation
    return -1, [], []


def align_scanner(scanners, scanner, offsets, orientation):
    aligned = [
        [
            sign0 * b[col0] + offsets[0],
            sign1 * b[col1] + offsets[1],
            sign2 * b[col2] + offsets[2],
        ]
        for b in scanners[scanner]
        for (sign0, col0), (sign1, col1), (sign2, col2) in [orientation]
    ]
    scanners[scanner] = aligned


def align_scanners(scanners):
    aligned, unaligned = [0], list(range(1, len(scanners)))
    all_offsets = [[0, 0, 0]]

    while unaligned:
        for i in aligned:
            other, offsets, orientation = find_overlapping(scanners, i, unaligned)
            if other != -1:
                align_scanner(scanners, other, offsets, orientation)
                aligned.append(other)
                unaligned.remove(other)
                all_offsets.append(offsets)

    return all_offsets


def day19_part1(scanners) -> int:
    scanners = deepcopy(scanners)
    align_scanners(scanners)
    return len(set(tuple(beacon) for beacon in chain.from_iterable(scanners)))


def day19_part2(scanners) -> int:
    def manhattan_distance(point1, point2):
        return sum(abs(a - b) for a, b in zip(point1, point2))

    offsets = align_scanners(scanners)
    return max(manhattan_distance(p1, p2) for p1, p2 in combinations(offsets, 2))


@pytest.fixture(autouse=True, name="test_data")
def fixture_test_data():
    return parse_input("data/day19_test.txt")


def test_part1(test_data):
    assert day19_part1(test_data) == 79


def test_part2(test_data):
    assert day19_part2(test_data) == 3621


if __name__ == "__main__":
    input_data = parse_input("data/day19.txt")

    print("Day 19 Part 1:")
    print(day19_part1(input_data))

    print("Day 19 Part 2:")
    print(day19_part2(input_data))
