# Advent of Code - Day 10: The Stars Align

from collections import Counter, namedtuple


class Point:
    def __init__(self, x, y, vx, vy):
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy

    def step_forward(self):
        self.x += self.vx
        self.y += self.vy

    def step_back(self):
        self.x -= self.vx
        self.y -= self.vy


def parse_points(data):
    points = []
    for line in data:
        s = (
            line.replace("position=<", "")
            .replace("> velocity=<", ",")
            .replace(">", "")
            .split(",")
        )
        p = Point(int(s[0]), int(s[1]), int(s[2]), int(s[3]))
        points.append(p)
    return points


def day10part1():

    def region_height():
        yset = {p.y for p in points}
        return max(yset) - min(yset) + 1

    def print_region():
        top = min({p.y for p in points})
        bottom = max({p.y for p in points})
        left = min({p.x for p in points})
        right = max({p.x for p in points})
        for j in range(top, bottom + 1):
            for i in range(left, right + 1):
                c = "#" if [p for p in points if p.x == i and p.y == j] else "."
                print(c, end="")
            print()

    oldh = region_height()
    sec = 0
    while True:
        # move points
        for p in points:
            p.step_forward()

        h = region_height()

        if h < oldh:
            # region shrunk, keep moving points
            oldh = h
            sec += 1
            continue
        else:
            # me moved away from the minimum
            # let's put the points back in place and exit the loop
            for p in points:
                p.step_back()
            break

    print_region()
    return sec


if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day10.txt", "r") as data_file:
        data = data_file.read().splitlines()
    points = parse_points(data)

    print("Day 10 Part 1:")
    sec = day10part1()
    print("Day 10 Part 2:")
    print(sec)
