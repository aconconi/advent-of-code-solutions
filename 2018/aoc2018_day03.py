# Advent of Code - Day 3: No Matter How You Slice It

from collections import Counter, namedtuple


class Rectangle:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def containsPoint(self, x, y):
        if self.x1 <= x <= self.x2 and self.y1 <= x <= self.y2:
            return True
        else:
            return False

    def overlap(self, other):
        if (
            self.containsPoint(other.x1, other.y1)
            or self.containsPoint(other.x1, other.y2)
            or self.containsPoint(other.x2, other.y1)
            or self.containsPoint(other.x2, other.y2)
        ):
            return True
        else:
            return False

    def enumeratePoints(self):
        points = []
        for i in range(self.y1, self.y2):
            for j in range(self.x1, self.x2):
                points.append(Point(i, j))
        return points


if __name__ == "__main__":
    # read input file into lines
    with open("data/day03.txt", "r") as data_file:
        data = data_file.read().splitlines()

    # parse data lines into an array of claims
    Claim = namedtuple("Claim", ["id", "x", "y", "w", "h"])
    claims = []
    for line in data:
        s = line.split()
        id = int(s[0][1:])
        x = int(s[2][:-1].split(",")[0])
        y = int(s[2][:-1].split(",")[1])
        w = int(s[3].split("x")[0])
        h = int(s[3].split("x")[1])
        claims.append(Claim(id, x, y, w, h))

    # count points
    # claims = [Claim(100,1,1,1,1),Claim(140,1,1,1,1), Claim(200,3,2,5,4)]
    Point = namedtuple("Point", ["x", "y"])
    countPoints = Counter()

    for c in claims:
        for i in range(c.y, c.y + c.h):
            for j in range(c.x, c.x + c.w):
                p = Point(j, i)
                countPoints.update([p])

    # drop points with count < 2
    for p, k in list(countPoints.items()):
        if k <= 1:
            countPoints.pop(p)

    print("Day 03 Part 1:")
    print(len(countPoints.items()))

    solClaims = claims.copy()
    for c in claims:
        toBeRemoved = False
        for i in range(c.y, c.y + c.h):
            for j in range(c.x, c.x + c.w):
                p = Point(j, i)
                if countPoints[p] > 1:
                    toBeRemoved = True
                    break
            if toBeRemoved:
                break
        if toBeRemoved:
            solClaims.remove(c)

    print("Day 03 Part 2:")
    assert len(solClaims) == 1
    print(solClaims[0].id)
