"""
    Advent of Code 2015
    Day 01: Not Quite Lisp
"""

def parse_input(file_name):
    with open(file_name, "r", encoding="ascii") as data_file:
        return data_file.readline()


def day01_part1(data):
    return data.count("(") - data.count(")")

def day01_part2(data):
    floor = 0
    for i, c in enumerate(data):    
        floor += 1 if c == "(" else -1
        if floor == -1:
            break
    return i + 1

if __name__ == "__main__":
    input_data = parse_input("data/day01.txt")

    print("Day 01 Part 1:")
    print(day01_part1(input_data))

    print("Day 01 Part 2:")
    print(day01_part2(input_data))
