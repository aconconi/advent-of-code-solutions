"""
Advent of Code 2026
Day 09:
"""

import pytest

Position = tuple[int, int]  # (row, column)
Edge = frozenset[Position]  # two adjacent tiles: {p, q}
Board = dict[Position, str]

UP, DOWN, LEFT, RIGHT = (-1, 0), (1, 0), (0, -1), (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)
CONNECTIONS: dict[str, set[Position]] = {
    "|": {UP, DOWN},
    "-": {LEFT, RIGHT},
    "F": {DOWN, RIGHT},
    "7": {DOWN, LEFT},
    "L": {UP, RIGHT},
    "J": {UP, LEFT},
}
SHAPES = {frozenset(directions): shape for shape, directions in CONNECTIONS.items()}
PRINT_TIMES: dict[str, int] = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def parse_input(file_name: str) -> Board:
    with open(file_name, encoding="ascii") as f:
        return {
            (row, col): tile
            for row, line in enumerate(f.read().splitlines())
            for col, tile in enumerate(line)
        }


def direction(source: Position, target: Position) -> Position:
    return target[0] - source[0], target[1] - source[1]


def edges_around(tiles: set[Position]) -> dict[Position, set[Edge]]:
    # The edges between each tile and its adjacent tiles:
    # {(0, 0), (0, 1), (1, 0)} -> {(0, 0): {{(0, 0), (0, 1)}, {(0, 0), (1, 0)}}, ...}
    return {
        p: {
            frozenset({p, q})
            for d in DIRECTIONS
            if (q := (p[0] + d[0], p[1] + d[1])) in tiles
        }
        for p in tiles
    }


def settle(
    edges_at: dict[Position, set[Edge]],
    on: set[Edge],
    off: set[Edge],
    todo: list[Position],
) -> None:
    # A tile with two edges on takes no more; a tile with only two possible
    # edges takes both. Updates on and off in place; when a tile changes,
    # the tiles at the other end of its changed edges are checked again.
    while todo:
        p = todo.pop()
        undecided = edges_at[p] - on - off
        connected = len(edges_at[p] & on)
        assert connected <= 2 <= connected + len(undecided), f"stuck at {p}"
        if undecided and connected == 2:
            off |= undecided
        elif undecided and connected + len(undecided) == 2:
            on |= undecided
        else:
            continue
        todo.extend(q for e in undecided for q in e)


def early_loop_edges(
    edges_at: dict[Position, set[Edge]], on: set[Edge], off: set[Edge]
) -> set[Edge]:
    # Undecided edges whose two tiles are already linked by edges that are on:
    # adding one would close a loop. Allowed only once everything is linked.
    segment: dict[Position, Position] = {}  # tile -> first tile of its segment
    for start in edges_at:
        stack = [start]
        while stack:
            p = stack.pop()
            if p not in segment:
                segment[p] = start
                stack.extend(q for e in edges_at[p] & on for q in e)
    if len(set(segment.values())) == 1:
        return set()
    return {
        e
        for p in edges_at
        for e in edges_at[p] - on - off
        if len({segment[q] for q in e}) == 1
    }


def deduce(board: Board, single_loop: bool) -> set[Edge]:
    # Decide which edges between adjacent tiles are in the loop (on) and which
    # are not (off); return the ones that are on. Known traces decide all
    # their edges. In part 2, when the local rule stalls, rule out the edges
    # that would close a loop too early and settle again.
    edges_at = edges_around({p for p, tile in board.items() if tile != "#"})
    known = {p: tile for p, tile in board.items() if tile in CONNECTIONS}
    on = {
        frozenset({p, (p[0] + d[0], p[1] + d[1])})
        for p, tile in known.items()
        for d in CONNECTIONS[tile]
    }
    assert on <= set().union(*edges_at.values()), "a trace points to # or off the board"
    off = {e for p in known for e in edges_at[p]} - on
    todo = list(edges_at)
    while True:
        settle(edges_at, on, off, todo)
        closing = early_loop_edges(edges_at, on, off) if single_loop else set()
        if not closing:
            return on
        off |= closing
        todo = [p for e in closing for p in e]


def traces(on: set[Edge]) -> Board:
    # Shape of every tile with both its edges decided:
    # {{(2, 0), (3, 0)}, {(2, 0), (2, 1)}, ...} -> {(2, 0): "F", ...}
    directions: dict[Position, set[Position]] = {}
    for e in on:
        p, q = e
        directions.setdefault(p, set()).add(direction(p, q))
        directions.setdefault(q, set()).add(direction(q, p))
    return {p: SHAPES[frozenset(d)] for p, d in directions.items() if len(d) == 2}


def get_print_time(position: Position, tile: str) -> int:
    # Base print time times the position factor, which starts at 1 and grows
    # by 1 per row from the top and by 1000 per column from the left:
    # (2, 1), "J" -> 13 * (1 + 2 + 1000) = 13039
    row, col = position
    return PRINT_TIMES[tile] * (1 + row + 1000 * col)


def day09_part1(board: Board) -> int:
    # Total print time of the traces that can be deduced with certainty.
    shapes = traces(deduce(board, single_loop=False))
    return sum(get_print_time(p, tile) for p, tile in shapes.items())


def day09_part2(board: Board) -> int:
    # Total print time of the board where all traces form a single loop.
    shapes = traces(deduce(board, single_loop=True))
    assert len(shapes) == sum(tile != "#" for tile in board.values()), "not deduced"
    return sum(get_print_time(p, tile) for p, tile in shapes.items())


@pytest.mark.parametrize(
    ("solve", "file_name", "expected"),
    [
        (day09_part1, "data/day09_test.txt", 290521),
        (day09_part2, "data/day09_test.txt", 662985),
    ],
    ids=["part1", "part2"],
)
def test_day09(solve, file_name: str, expected: int) -> None:
    assert solve(parse_input(file_name)) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day09.txt")
    print(f"Day 09 Part 1:\n{day09_part1(input_data)}")
    print(f"Day 09 Part 2:\n{day09_part2(input_data)}")
