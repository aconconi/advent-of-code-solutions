"""
Advent of Code 2026
Day 12: Unfathomable Workshop
"""

import heapq
from collections import deque
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from functools import cache
from math import inf
from typing import TypeVar

import pytest

EXPANSIONS = 8

Position = tuple[int, int]  # (row, column)
Side = str  # "N", "E", "S" or "W"
Distances = dict[tuple[Side, Side], float]  # between the doors of a room
Door = tuple[int, int, Side]  # (row, column, side) of a sub-room's door
Node = TypeVar("Node")

STEP = {"N": (-1, 0), "E": (0, 1), "S": (1, 0), "W": (0, -1)}
OPPOSITE = {"N": "S", "E": "W", "S": "N", "W": "E"}


@dataclass(frozen=True)
class Room:
    recursive: tuple[str, ...]  # grid of room names
    mundane: tuple[str, ...]  # grid of walls (#) and empty space (.)


def parse_input(file_name: str) -> dict[str, Room]:
    # 'Room "T":', then a recursive and a mundane grid of the same size
    # -> {"T": Room(recursive=("92tt9", ...), mundane=("##.##", ...)), ...}
    with open(file_name, encoding="ascii") as f:
        lines = [line for line in f.read().splitlines() if line.strip()]
    rooms = {}
    while lines:
        header, lines = lines[0], lines[1:]
        size = len(lines[0])
        recursive, mundane = lines[:size], lines[size : 2 * size]
        lines = lines[2 * size :]
        name = header.removeprefix('Room "').removesuffix('":')
        rooms[name] = Room(tuple(recursive), tuple(mundane))
    return rooms


def door(side: Side, size: int) -> Position:
    # The opening at the centre of a side of a size x size grid.
    middle = size // 2
    return {
        "N": (0, middle),
        "E": (middle, size - 1),
        "S": (size - 1, middle),
        "W": (middle, 0),
    }[side]


def mundane_distances(grid: tuple[str, ...]) -> Distances:
    # Distances between all pair of doors of a mundane room.
    size = len(grid)
    distances = {}
    for a in STEP:
        start = door(a, size)
        assert grid[start[0]][start[1]] == ".", f"no central door on {a}"
        steps = {start: 0}
        queue = deque([start])
        while queue:
            row, col = queue.popleft()
            for d_row, d_col in STEP.values():
                pos = (row + d_row, col + d_col)
                if (
                    0 <= pos[0] < size
                    and 0 <= pos[1] < size
                    and grid[pos[0]][pos[1]] == "."
                    and pos not in steps
                ):
                    steps[pos] = steps[row, col] + 1
                    queue.append(pos)
        for b in STEP:
            distances[a, b] = steps.get(door(b, size), inf)
    return distances


def shortest_distances(
    start: Node, edges: Callable[[Node], Iterator[tuple[Node, float]]]
) -> dict[Node, float]:
    # Dijkstra from start; edges(node) yields (neighbor, weight) pairs.
    steps: dict[Node, float] = {start: 0}
    queue: list[tuple[float, Node]] = [(0, start)]
    while queue:
        dist, node = heapq.heappop(queue)
        if dist > steps[node]:
            continue
        for neighbor, weight in edges(node):
            if dist + weight < steps.get(neighbor, inf):
                steps[neighbor] = dist + weight
                heapq.heappush(queue, (dist + weight, neighbor))
    return steps


def day12_part1(rooms: dict[str, Room], expansions: int = EXPANSIONS) -> int:
    # A room seen from outside is summed up by the steps between the doors at
    # the centre of its sides. A mundane room is solved directly, and a recursive
    # one is a small graph of its sub-rooms' doors, joined by their summaries
    # and by one step between facing doors,

    @cache
    def door_distances(name: str, depth: int) -> Distances:
        if depth == 0:
            return mundane_distances(rooms[name].mundane)
        grid = rooms[name].recursive
        size = len(grid)

        def edges(node: Door) -> Iterator[tuple[Door, float]]:
            row, col, side = node
            inside = door_distances(grid[row][col], depth - 1)
            for other in STEP:
                if other != side:
                    yield (row, col, other), inside[side, other]
            d_row, d_col = STEP[side]
            if 0 <= row + d_row < size and 0 <= col + d_col < size:
                yield (row + d_row, col + d_col, OPPOSITE[side]), 1

        outer = {side: (*door(side, size), side) for side in STEP}
        distances = {}
        for a, start in outer.items():
            steps = shortest_distances(start, edges)
            for b, end in outer.items():
                distances[a, b] = steps.get(end, inf)
        return distances

    return int(door_distances("T", expansions + 1)["W", "E"])


@pytest.mark.parametrize(
    ("solve", "file_name", "kwargs", "expected"),
    [
        (day12_part1, "data/day12_test.txt", {"expansions": 0}, 40),
        (day12_part1, "data/day12_test.txt", {}, 19472200),
    ],
    ids=["part1-1", "part1-2"],
)
def test_day12(solve, file_name: str, kwargs: dict, expected: int) -> None:
    assert solve(parse_input(file_name), **kwargs) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day12.txt")
    print(f"Day 12 Part 1:\n{day12_part1(input_data)}")
