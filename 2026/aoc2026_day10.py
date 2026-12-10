"""
Advent of Code 2026
Day 10: Icy Expanse
"""

from collections import deque
from collections.abc import Iterator
from dataclasses import dataclass, replace
from heapq import heappop, heappush
from math import prod

import pytest

Position = tuple[int, int]  # (row, column)

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)


@dataclass(frozen=True)
class Region:
    paths: frozenset[Position]  # every walkable tile, inlcuding robots and shelters
    robots: frozenset[Position]
    shelters: frozenset[Position]

    @classmethod
    def from_text(cls, block: str) -> "Region":
        tiles = {
            (row, col): tile
            for row, line in enumerate(block.splitlines())
            for col, tile in enumerate(line)
            if tile != "#"
        }
        return cls(
            frozenset(tiles),
            frozenset(pos for pos, tile in tiles.items() if tile == "@"),
            frozenset(pos for pos, tile in tiles.items() if tile == "S"),
        )

    def neighbors(self, pos: Position) -> Iterator[Position]:
        # Adjacent path tiles not taken by a robot.
        row, col = pos
        for d_row, d_col in DIRECTIONS:
            new_pos = (row + d_row, col + d_col)
            if new_pos in self.paths and new_pos not in self.robots:
                yield new_pos

    def move(self, pos: Position, direction: Position) -> Position:
        # Where a robot ends up after a command: one tile on, or where it was.
        new_pos = (pos[0] + direction[0], pos[1] + direction[1])
        return new_pos if new_pos in self.paths else pos


def parse_input(file_name: str) -> list[Region]:
    with open(file_name, encoding="ascii") as f:
        return [Region.from_text(block) for block in f.read().split("\n\n")]


def distance_to_shelter(region: Region, robot: Position) -> int:
    # Fewest moves from the robot to the nearest shelter (breadth-first).
    distance = {robot: 0}
    queue = deque([robot])
    while queue:
        pos = queue.popleft()
        if pos in region.shelters:
            return distance[pos]
        for neighbor in region.neighbors(pos):
            if neighbor not in distance:
                distance[neighbor] = distance[pos] + 1
                queue.append(neighbor)
    raise ValueError(f"no shelter reachable from {robot}")


def all_shelter_distances(region: Region) -> dict[Position, int]:
    # Distance from every path tile to its nearest shelter.
    empty = replace(region, robots=frozenset())
    distance = dict.fromkeys(region.shelters, 0)
    queue = deque(region.shelters)
    while queue:
        pos = queue.popleft()
        for neighbor in empty.neighbors(pos):
            if neighbor not in distance:
                distance[neighbor] = distance[pos] + 1
                queue.append(neighbor)
    return distance


def broadcast_instructions(region: Region) -> int:
    # A* over the joint positions of all robots. Every instruction
    # moves all of them at once, so no robot gets home in fewer
    # instructions than its own distance: the largest one is a
    # safe estimate for A*.
    distance = all_shelter_distances(region)
    start = tuple(region.robots)
    best = {start: 0}
    frontier = [(max(distance[pos] for pos in start), 0, start)]
    while frontier:
        _, steps, robots = heappop(frontier)
        if all(pos in region.shelters for pos in robots):
            return steps
        for direction in DIRECTIONS:
            moved = tuple(region.move(pos, direction) for pos in robots)
            if steps + 1 < best.get(moved, steps + 2):
                best[moved] = steps + 1
                estimate = max(distance[pos] for pos in moved)
                heappush(frontier, (steps + 1 + estimate, steps + 1, moved))
    raise ValueError("the robots can't all reach a shelter")


def day10_part1(regions: list[Region]) -> int:
    return prod(
        sum(distance_to_shelter(region, robot) for robot in region.robots)
        for region in regions
    )


def day10_part2(regions: list[Region]) -> int:
    return prod(broadcast_instructions(region) for region in regions)


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day10_part1, "data/day10_test.txt", 48384),
        (day10_part2, "data/day10_test.txt", 21 * 16 * 34),
    ],
    ids=["part1", "part2"],
)
def test_day10(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day10.txt")
    print(f"Day 10 Part 1:\n{day10_part1(input_data)}")
    print(f"Day 10 Part 2:\n{day10_part2(input_data)}")
