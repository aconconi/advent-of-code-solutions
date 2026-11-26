# Advent of Code - Day 6: Chronal Coordinates

from collections import Counter, namedtuple

# test data
# data = ['1, 1', '1, 6', '8, 3', '3, 4', '5, 5', '8, 9']


# taxicab aka Manhattan distance
def taxicab_distance(x1, y1, x2, y2):
    return abs(x2 - x1) + abs(y2 - y1)


# simple matrix filled with initValue and of size num_rows x num_columns
# def twoD_array_init(initValue, num_rows, num_columns):
#    return [[initValue for i in range(num_columns)] for j in range(num_rows)]

if __name__ == "__main__":
    # load data from puzzle input file
    with open("data/day06.txt", "r") as data_file:
        data = data_file.read().splitlines()

    # parse data rows and store coordinates into a list of points
    Point = namedtuple("Point", ["x", "y"])
    points = []
    for l in data:
        x = int(l.split(",")[0])
        y = int(l.split(",")[1])
        points.append(Point(x, y))

    # find the boundaries of the finite region
    left = right = points[0].x
    top = bottom = points[0].y
    for p in points:
        if p.x < left:
            left = p.x
        if p.x > right:
            right = p.x
        if p.y < top:
            top = p.y
        if p.y > bottom:
            bottom = p.y

    # need maxPossibleDist to find the minimum distance in the loop below
    maxPossibleDist = taxicab_distance(left, top, right, bottom)

    # it's a Voronoi diagram with taxicab distance
    def day06part1():
        count = Counter()
        # for each location in the grid
        for y in range(top, bottom + 1):
            for x in range(left, right + 1):
                # find closest point
                minDist = maxPossibleDist  # make sure at least one point matches
                claimer = None
                for p in points:
                    dist = taxicab_distance(x, y, p.x, p.y)
                    # print(i, p, dist)
                    if dist < minDist:
                        # new closest point found
                        minDist = dist
                        claimer = p
                    elif dist == minDist:
                        # another point with same distance found, invalidate any existing claim
                        claimer = None
                # only unique claims are counted
                if claimer:
                    count.update([claimer])
        return count.most_common(1)[0][1]

    # parking here the first version, less idiomatic
    # # for each location in the grid
    # for y in range(top, bottom+1):
    #     for x in range(left, right+1):
    #         # find closest point
    #         minDist = maxPossibleDist  # make sure at least one point matches
    #         uniqueClaim = True
    #         for i, p in enumerate(points):
    #             dist = taxicab_distance(x,y,p.x,p.y)
    #             # print(i, p, dist)
    #             if dist < minDist:
    #                 # new closest point found
    #                 minDist = dist
    #                 claimer = i
    #                 uniqueClaim = True
    #             elif dist == minDist:
    #                 # another point with same distance found
    #                 uniqueClaim = False
    #         # only unique claims are counted
    #         if uniqueClaim:
    #             count.update([claimer])

    print("Day 06 Part 1:")
    print(day06part1())

    # Part 2

    def day06part2():
        totalRegion = 0
        maxDistance = 10000  # magic number from puzzle statement
        # for each location in the grid calculate sum of distances from points
        for y in range(top, bottom + 1):
            for x in range(left, right + 1):
                sumDist = 0
                for p in points:
                    dist = taxicab_distance(x, y, p.x, p.y)
                    sumDist += dist
                if sumDist < maxDistance:
                    totalRegion += 1
        return totalRegion

    print("Day 06 Part 2:")
    print(day06part2())
