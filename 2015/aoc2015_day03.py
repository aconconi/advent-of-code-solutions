"""
Advent of Code 2015
Day 03: Perfectly Spherical Houses in a Vacuum
"""


def parse_input(file_name):
    with open(file_name, "r", encoding="ascii") as data_file:
        return data_file.readline()


move = {
    "^": lambda pos: (pos[0], pos[1] + 1),
    "v": lambda pos: (pos[0], pos[1] - 1),
    ">": lambda pos: (pos[0] + 1, pos[1]),
    "<": lambda pos: (pos[0] - 1, pos[1]),
}


def day03_part1(data):
    pos = 0, 0
    houses = {pos}
    for d in data:
        pos = move[d](pos)
        houses.add(pos)
    return len(houses)


def day03_part2(data):
    pos = [(0, 0), (0, 0)]
    houses = {(0, 0)}
    t = 0
    for d in data:
        t ^= 1
        pos[t] = move[d](pos[t])
        houses.add(pos[t])
    return len(houses)


if __name__ == "__main__":
    input_data = parse_input("data/day03.txt")

    print("Day 03 Part 1:")
    print(day03_part1(input_data))

    print("Day 03 Part 2:")
    print(day03_part2(input_data))
