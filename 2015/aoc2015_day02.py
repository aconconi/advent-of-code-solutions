"""
    Advent of Code 2015
    Day 02: I Was Told There Would Be No Math
"""

import re


def parse_input(file_name):
    with open(file_name, "r", encoding="ascii") as data_file:
        return [
            tuple(int(a) for a in re.findall(r"-?\d+", line))
            for line in data_file.read().splitlines()
        ]


def paper(entry):
    l, w, h = entry
    a, b, c = l * w, w * h, h * l
    return 2 * (a + b + c) + min(a, b, c)


def ribbon(entry):
    a, b, c = sorted(entry)
    return 2 * a + 2 * b + a * b * c


def day02_part1(data):
    return sum(paper(entry) for entry in data)


def day02_part2(data):
    return sum(ribbon(entry) for entry in data)


if __name__ == "__main__":
    input_data = parse_input("data/day02.txt")

    print("Day 02 Part 1:")
    print(day02_part1(input_data))

    print("Day 02 Part 2:")
    print(day02_part2(input_data))
