"""
Advent of Code 2026
Day 07: Lava Flows
"""

import pytest
import sympy as sp

Coordinates = tuple[int, int]


def coordinates(name: str) -> tuple[sp.Symbol, sp.Symbol]:
    # "A" -> (A_x, A_y)
    return sp.symbols(f"{name}_x {name}_y")


def symbolic_vector(name: str) -> sp.Matrix:
    # "A" -> column vector (A_x, A_y)
    return sp.Matrix(coordinates(name))


def numeric_vector(text: str) -> sp.Matrix:
    # "123,456" or "-2,+8" -> column vector
    return sp.Matrix([int(v) for v in text.split(",")])


def parse_input(file_name: str) -> list[sp.Expr]:
    # Parse each line into two equations (x and y), each equal to zero:
    # "A is at 123,456"       -> A_x - 123, A_y - 456
    # "B is -2,+8 from A"     -> B_x - A_x + 2, B_y - A_y - 8
    # "D is between E and B"  -> 2*D_x - E_x - B_x, 2*D_y - E_y - B_y
    equations = []
    with open(file_name, encoding="ascii") as f:
        for line in f.read().splitlines():
            match line.split():
                case [name, "is", "at", position]:
                    equations += symbolic_vector(name) - numeric_vector(position)
                case [name, "is", "between", a, "and", b]:
                    equations += (
                        2 * symbolic_vector(name)
                        - symbolic_vector(a)
                        - symbolic_vector(b)
                    )
                case [name, "is", delta, "from", ref]:
                    equations += (
                        symbolic_vector(name)
                        - symbolic_vector(ref)
                        - numeric_vector(delta)
                    )
                case _:
                    raise ValueError(f"unknown line: {line}")
    return equations


def locate(equations: list[sp.Expr], target: str) -> Coordinates:
    # Solve all the equations together and return the position of target:
    # [A_x - 123, A_y - 456, B_x - A_x + 2, B_y - A_y - 8], "B" -> (121, 464)

    # Every symbol that appears in the equations is an unknown.
    unknowns = list(set().union(*(eq.free_symbols for eq in equations)))

    # linsolve returns a set containing a single solution: a tuple with one
    # value per unknown, in the same order as unknowns.
    (solution,) = sp.linsolve(equations, unknowns)
    values = dict(zip(unknowns, solution))
    x, y = (values[s] for s in coordinates(target))

    # There are more unknowns than equations, so the rules do not fix every
    # name. For those names the value is still an expression containing other
    # unknowns, e.g. 33714 - GKF_x, instead of a number.
    assert x.is_Integer and y.is_Integer, f"{target} is not determined: {x}, {y}"
    return int(x), int(y)


def day07_part1(equations: list[sp.Expr]) -> Coordinates:
    return locate(equations, "SHOVEL")


def day07_part2(equations: list[sp.Expr]) -> Coordinates:
    return locate(equations, "X")


@pytest.mark.parametrize(
    ("solve_part", "file_name", "kwargs", "expected"),
    [
        (day07_part1, "data/day07_test.txt", {}, (10185, 13797)),
    ],
    ids=["part1"],
)
def test_day07(solve_part, file_name: str, kwargs: dict, expected: object) -> None:
    assert solve_part(parse_input(file_name), **kwargs) == expected


if __name__ == "__main__":
    input_data = parse_input("data/day07.txt")
    print(f"Day 07 Part 1:\n{day07_part1(input_data)}")
    print(f"Day 07 Part 2:\n{day07_part2(input_data)}")
