# Advent of Code - Day 11: Chronal Charge

from copy import deepcopy
from functools import lru_cache


class Grid:
    def __init__(self, gridSerial, gridSize):
        self.gridSerial = gridSerial
        self.gridSize = gridSize

        # grid is defined as a list of rows, and each row is a list of columns
        self.gridRows = [
            [self.cell_power(x, y) for x in range(1, gridSize + 1)]
            for y in range(1, gridSize + 1)
        ]
        # alternate definition with monodimensional array and on the fly index calculation
        # self.gridRows = [self.cell_power(x,y) for y in range(1,gridSize+1) for x in range(1,gridSize+1)]

        # pre-processed matrix to speed up search
        self.aux = deepcopy(self.gridRows)
        for i in range(0, gridSize):
            for j in range(1, gridSize):
                self.aux[i][j] += self.aux[i][j - 1]
        for i in range(1, gridSize):
            for j in range(0, gridSize):
                self.aux[i][j] += self.aux[i - 1][j]

    def __repr__(self):
        return str(self.gridRows)

    def cell_power(self, x, y):
        assert 1 <= x <= self.gridSize
        assert 1 <= y <= self.gridSize
        rackID = x + 10
        power = rackID * y
        power += self.gridSerial
        power *= rackID
        power = int(str(power)[-3:-2])
        power -= 5
        return power

    def getLevel(self, x, y):
        # pay attention: grid is an array of rows, so y is the first index to be used
        # also, the first index in gridRows is 0, whereas in the puzzle X and Y start from 1
        return self.gridRows[y - 1][x - 1]
        # return self.gridRows[(y-1)*self.gridSize + x-1]

    def print_subgrid(self, inputX, inputY, size):
        for y in range(inputY, inputY + size):
            for x in range(inputX, inputX + size):
                print("({:d},{:d}:{:+d})".format(x, y, self.getLevel(x, y)), end=" ")
            print()

    def print_auxgrid(self, inputX, inputY, size):
        for y in range(inputY, inputY + size):
            for x in range(inputX, inputX + size):
                print("({:d},{:d}:{:+d})".format(x, y, self.getAux(x, y)), end=" ")
            print()

    def subgrid_total_power(self, inputX, inputY, size):
        assert 1 <= inputX <= self.gridSize - size + 1
        assert 1 <= inputY <= self.gridSize - size + 1
        return sum(
            [
                self.getLevel(x, y)
                for x in range(inputX, inputX + size)
                for y in range(inputY, inputY + size)
            ]
        )
        # return sum( [ sum(self.gridRows[(y-1)*self.gridSize+inputX-1:size]) for y in range(inputY, inputY+size)] )

    # feeble attempt to speed up the search with memoization
    @lru_cache(maxsize=300 * 300 * 300)
    def recursive_subgrid_total_power(self, inputX, inputY, size):
        assert size > 0
        assert 1 <= inputX <= self.gridSize - size + 1
        assert 1 <= inputY <= self.gridSize - size + 1
        if size == 1:
            return self.getLevel(inputX, inputY)
        else:
            bottomBoundary = sum(
                [
                    self.getLevel(x, inputY + size - 1)
                    for x in range(inputX, inputX + size)
                ]
            )
            rightBoundary = sum(
                [
                    self.getLevel(inputX + size - 1, y)
                    for y in range(inputY, inputY + size - 1)
                ]
            )
            sub = self.recursive_subgrid_total_power(inputX, inputY, size - 1)
            total = bottomBoundary + rightBoundary + sub
            # print("size", size, "bottomBoundary", bottomBoundary, "rightBoundary", rightBoundary, "sub", sub, "total", total)
            return total

    def getAux(self, x, y):
        return self.aux[y - 1][x - 1]

    def sum_aux_area(self, x1, y1, x2, y2):
        if x2 <= x1 or y2 <= x2:
            return 0
        else:
            return sum(
                [
                    self.aux[y - 1][x - 1]
                    for x in range(x1, x2 + 1)
                    for y in range(y1, y2 + 1)
                ]
            )

    def aux_subgrid_total_power(self, inputX, inputY, size):
        assert size > 0
        assert 1 <= inputX <= self.gridSize
        assert 1 <= inputY <= self.gridSize
        if size == 1:
            return self.getLevel(inputX, inputY)
        else:
            result = self.getAux(inputX + size - 1, inputY + size - 1)
            if inputY > 1:
                result -= self.getAux(inputX + size - 1, inputY - 1)
            if inputX > 1:
                result -= self.getAux(inputX - 1, inputY + size - 1)
            if inputX > 1 and inputY > 1:
                result += self.getAux(inputX - 1, inputY - 1)
            return result


def day11part1(grid):
    # find max 3x3 square
    maxLevel = 0
    level = 0
    maxX = 0
    maxY = 0

    for y in range(1, grid.gridSize - 1):
        for x in range(1, grid.gridSize - 1):
            level = grid.aux_subgrid_total_power(x, y, 3)
            if level > maxLevel:
                maxLevel = level
                maxX = x
                maxY = y
    return "{:d},{:d}".format(maxX, maxY)


def day11part2(grid):

    # find max NxN square
    maxLevel = 0
    level = 0
    maxX = 0
    maxY = 0
    maxS = 0

    for s in range(1, grid.gridSize + 1):
        # print("size", s, end='')
        checks = 0
        for y in range(1, grid.gridSize - s + 2):
            for x in range(1, grid.gridSize - s + 2):
                # print("({:d},{:d})".format(x, y))
                checks += 1
                level = grid.aux_subgrid_total_power(x, y, s)
                if level > maxLevel:
                    maxLevel = level
                    maxX = x
                    maxY = y
                    maxS = s
        # print("  checks", checks)
    return "{:d},{:d},{:d}".format(maxX, maxY, maxS)


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day11.txt", "r") as data_file:
        data = int(data_file.read().splitlines()[0])

    # generate grid
    grid = Grid(data, 300)
    print("Day 11 Part 1:")
    print(day11part1(grid))

    print("Day 11 Part 2:")
    print(day11part2(grid))
