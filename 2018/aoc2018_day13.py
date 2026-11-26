# Advent of Code - Day 13: Mine Cart Madness

from collections import Counter
from enum import IntEnum
from itertools import cycle


class Direction(IntEnum):
    LEFT = (1,)
    UP = (2,)
    RIGHT = (3,)
    DOWN = 4


directionChars = {
    "^": Direction.UP,
    "v": Direction.DOWN,
    "<": Direction.LEFT,
    ">": Direction.RIGHT,
}


class Cart:
    def __init__(self, id, row, col, dir):
        self.id = id
        self.row = row
        self.col = col
        self.dir = dir
        self.turns = cycle([-1, 0, +1])

    def __lt__(self, other):
        return (self.row < other.row) or self.row == other.row and self.col < other.col

    def __eq__(self, other):
        return self.row == other.row and self.col == other.col

    def __repr__(self):
        return (
            "id:"
            + str(self.id)
            + " row:"
            + str(self.row)
            + " col:"
            + str(self.col)
            + " dir:"
            + str(self.dir)
        )

    def cross_turn(self):
        turn = next(self.turns)
        if turn == 0:
            return self.dir
        elif turn == -1:  # turn left
            if self.dir == Direction.UP:
                return Direction.LEFT
            if self.dir == Direction.RIGHT:
                return Direction.UP
            if self.dir == Direction.DOWN:
                return Direction.RIGHT
            if self.dir == Direction.LEFT:
                return Direction.DOWN
        elif turn == +1:  # turn right
            if self.dir == Direction.UP:
                return Direction.RIGHT
            if self.dir == Direction.RIGHT:
                return Direction.DOWN
            if self.dir == Direction.DOWN:
                return Direction.LEFT
            if self.dir == Direction.LEFT:
                return Direction.UP

    def get_next_move(self):
        cell = grid[self.row][self.col]
        # print("moving cart", self, "on cell", cell, end='')
        if cell == "|":
            return (
                self.dir
                if self.dir == Direction.UP or self.dir == Direction.DOWN
                else None
            )
        if cell == "-":
            return (
                self.dir
                if self.dir == Direction.LEFT or self.dir == Direction.RIGHT
                else None
            )
        if cell == "+":
            return self.cross_turn()
        if cell == "/":
            if self.dir == Direction.UP:
                return Direction.RIGHT
            elif self.dir == Direction.LEFT:
                return Direction.DOWN
            if self.dir == Direction.DOWN:
                return Direction.LEFT
            elif self.dir == Direction.RIGHT:
                return Direction.UP
        if cell == "\\":
            if self.dir == Direction.UP:
                return Direction.LEFT
            elif self.dir == Direction.RIGHT:
                return Direction.DOWN
            if self.dir == Direction.DOWN:
                return Direction.RIGHT
            elif self.dir == Direction.LEFT:
                return Direction.UP

        # inconsistent state reached, exit with error
        print("unknown cell", cell)
        exit(1)

    def step(self):
        move = self.get_next_move()
        # print(" with move", move)
        self.dir = move
        if move == Direction.UP:
            self.row -= 1
        elif move == Direction.DOWN:
            self.row += 1
        elif move == Direction.LEFT:
            self.col -= 1
        elif move == Direction.RIGHT:
            self.col += 1
        else:
            print("unknown move", move)
            exit(1)


def collision(carts):
    locations = [(c.row, c.col) for c in carts]
    return any(locations.count(z) > 1 for z in locations)


def print_grid():
    for j, line in enumerate(grid):
        for i, char in enumerate(line):
            z = [c for c in carts if c.row == j and c.col == i]
            if z:
                if z[0].dir == Direction.UP:
                    print("^", end="")
                if z[0].dir == Direction.LEFT:
                    print("<", end="")
                if z[0].dir == Direction.RIGHT:
                    print(">", end="")
                if z[0].dir == Direction.DOWN:
                    print("v", end="")
            else:
                print(char, end="")
        print()


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day13.txt", "r") as data_file:
        data = data_file.read().splitlines()

    # read grid
    carts = []
    grid = []
    id = 0
    for row, line in enumerate(data):
        grid.append([])
        for col, cell in enumerate(line):
            if cell in directionChars:
                carts.append(Cart(id, row, col, directionChars[cell]))
                id += 1
                if cell == "^" or cell == "v":
                    cell = "|"
                if cell == "<" or cell == ">":
                    cell = "-"
            grid[row] += cell

    tick = 0
    firstCollision = None

    while True:
        tick += 1
        carts.sort()
        # print(tick)
        # print_grid()
        for c in carts:
            c.step()
            if collision(carts):
                if firstCollision is None:
                    firstCollision = (c.col, c.row)
                # colliding = [z for z in carts if z == c]
                # print(colliding)
                carts = [z for z in carts if z != c]
        if len(carts) == 1:
            break

    assert firstCollision is not None
    print("Day 13 Part 1:")
    print("{},{}".format(*firstCollision))
    print("Day 13 Part 2:")
    print("{},{}".format(carts[0].col, carts[0].row))
