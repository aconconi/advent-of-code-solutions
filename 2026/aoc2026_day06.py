"""
Advent of Code 2026
Day 06: Obscured Airfield
"""

from collections import defaultdict, deque
from collections.abc import Iterator

import pytest

Coordinates = tuple[int, int]
Graph = dict[int, set[int]]
Layout = dict[int, Coordinates]  # light ID -> position

ANCHORS: Layout = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
TARGET = 2026

TEST_ANCHORS: Layout = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
TEST_TARGET = 7


def parse_input(file_name: str) -> Graph:
    graph = defaultdict(set)
    with open(file_name, encoding="ascii") as f:
        for line in f.read().splitlines():
            node, neighbors = line.split("-")
            for n in neighbors.split(","):
                graph[int(node)].add(int(n))
                graph[int(n)].add(int(node))
    return dict(graph)


def distances(graph: Graph, start: int) -> dict[int, int]:
    # BFS from start: shortest number of steps to every reachable node.
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for n in graph[node]:
            if n not in dist:
                dist[n] = dist[node] + 1
                queue.append(n)
    return dist


def grid_layout(graph: Graph) -> Layout:
    # Pick any corner as top-left (0, 0) and an adjacent one as top-right
    # (0, side). Then d(top_left, v) = r + c and d(top_right, v) = r + side - c.
    corners = [light for light, neighbors in graph.items() if len(neighbors) == 2]
    dist_top_left = distances(graph, corners[0])
    side = max(dist_top_left.values()) // 2
    top_right = next(c for c in corners if dist_top_left[c] == side)
    dist_top_right = distances(graph, top_right)
    layout = {}
    for light in graph:
        c = (dist_top_left[light] - dist_top_right[light] + side) // 2
        layout[light] = (dist_top_left[light] - c, c)
    return layout


def orientations(layout: Layout) -> Iterator[Layout]:
    # The 8 rotations/flips of the whole grid.
    for swap in (False, True):
        for sr in (1, -1):
            for sc in (1, -1):
                yield {
                    light: (sr * c, sc * r) if swap else (sr * r, sc * c)
                    for light, (r, c) in layout.items()
                }


def translate(layout: Layout, dx: int, dy: int) -> Layout:
    # Move every light by (dx, dy).
    return {light: (x + dx, y + dy) for light, (x, y) in layout.items()}


def align(layout: Layout, light: int, position: Coordinates) -> Layout:
    # Translate the whole layout so that light lands exactly on position.
    x, y = layout[light]
    return translate(layout, position[0] - x, position[1] - y)


def day06_part1(graph: Graph) -> int:
    # The center of a graph is the set of vertices of minimum eccentricity.
    # The eccentricity of a vertex v is the greatest distance between v and
    # any other vertex.
    return min(graph, key=lambda light: max(distances(graph, light).values()))


def day06_part2(graph: Graph, target: int, anchors: Layout) -> Coordinates:
    # Align every orientation on the first anchor and keep the first layout
    # where all the anchors land on their positions.
    anchor, goal = next(iter(anchors.items()))
    aligned_layouts = (
        align(layout, anchor, goal) for layout in orientations(grid_layout(graph))
    )
    matching_layout = next(
        layout
        for layout in aligned_layouts
        if all(layout[light] == pos for light, pos in anchors.items())
    )
    return matching_layout[target]


@pytest.mark.parametrize(
    ("solve", "file_name", "kwargs", "expected"),
    [
        (day06_part1, "data/day06_test.txt", {}, 6),
        (
            day06_part2,
            "data/day06_test.txt",
            {"target": TEST_TARGET, "anchors": TEST_ANCHORS},
            (12, 22),
        ),
    ],
    ids=["part1", "part2"],
)
def test_day06(solve, file_name: str, kwargs: dict, expected: object) -> None:
    assert solve(parse_input(file_name), **kwargs) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day06.txt")
    print(f"Day 06 Part 1:\n{day06_part1(input_data)}")
    print(f"Day 06 Part 2:\n{day06_part2(input_data, TARGET, ANCHORS)}")
